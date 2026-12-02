"""Measure speech and translation on this Mac, and write the data the homepage draws.

Stop the notebook server first: both use the same GPU, and sharing it skews the numbers.

    .venv/bin/python scripts/benchmark.py

Writes
    docs/data.js          every measurement, plus the demo sentence's waveform (window.BENCH)
    docs/media/demo.m4a   the demo sentence, spoken
and prints a Markdown summary for the README.

It calls the same functions the server uses (server._synthesize, server._translate), so the
numbers describe the app, not a different setup.
"""

import json
import os
import platform
import statistics
import subprocess
import sys
import tempfile
import time
import wave
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import server  # noqa: E402  (sets HF offline mode once the models are cached)

DOCS = ROOT / "docs"
MEDIA = DOCS / "media"
VOICE = "zf_xiaobei"
RUNS = 3

# Everyday sentences of increasing length, the kind people type into the notebook.
SENTENCES = [
    "你好。",
    "今天天气很好。",
    "我在银行工作，今天学了三个新词。",
    "明天我想去公园散步，你要不要一起来？",
    "我每天早上七点起床，先喝一杯咖啡，然后坐地铁去公司上班。",
    "周末我们去了一家新开的饭馆，菜很好吃，价格也不贵，服务员还送了我们一盘水果。下次我想带父母一起去。",
    "学习中文最难的不是汉字，而是声调。同一个音节，声调不同，意思就完全不一样。所以我每天都会大声朗读二十分钟，"
    "听自己的发音，再和录音比较。慢慢地，我发现自己说话越来越自然了，朋友们也说我的中文进步了很多。",
]
DEMO = "明天我想去公园散步，你要不要一起来？"


def timed(fn, *args):
    start = time.perf_counter()
    result = fn(*args)
    return time.perf_counter() - start, result


def snapshot_bytes(model_id):
    snap = server._hf_home / "hub" / ("models--" + model_id.replace("/", "--")) / "snapshots"
    return sum(p.stat().st_size for p in snap.rglob("*") if p.is_file())


def weight_stats(params, bits=None):
    """Logical parameter count and stored bytes. Quantized weights pack 32/bits values per uint32."""
    from mlx.utils import tree_flatten

    flat = dict(tree_flatten(params))
    logical = stored = 0
    for key, arr in flat.items():
        stored += arr.nbytes
        if key.endswith(("scales", "biases")) and key.rsplit(".", 1)[0] + ".weight" in flat and bits:
            continue  # quantization overhead, not parameters
        if bits and str(arr.dtype) == "mlx.core.uint32":
            logical += arr.size * 32 // bits
        else:
            logical += arr.size
    return logical, stored


def hardware():
    import mlx.core as mx

    info = mx.device_info()
    gpu_cores = None
    try:
        out = subprocess.run(
            ["system_profiler", "SPDisplaysDataType", "-json"], capture_output=True, text=True, timeout=30
        ).stdout
        for gpu in json.loads(out).get("SPDisplaysDataType", []):
            if gpu.get("sppci_cores"):
                gpu_cores = int(gpu["sppci_cores"])
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    return {
        "chip": info.get("device_name", platform.processor()),
        "memory_gb": round(info["memory_size"] / 2**30),
        "gpu_cores": gpu_cores,
        "macos": platform.mac_ver()[0],
        "python": platform.python_version(),
        "mlx": version("mlx"),
        "mlx_audio": version("mlx-audio"),
        "mlx_lm": version("mlx-lm"),
    }


def read_wav(path):
    import numpy as np

    with wave.open(str(path)) as w:
        rate = w.getframerate()
        pcm = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float32) / 32768
    return pcm, rate


def peaks(samples, buckets=180):
    import numpy as np

    edges = np.linspace(0, len(samples), buckets + 1, dtype=int)
    top = max(float(np.abs(samples).max()), 1e-6)
    return [round(float(np.abs(samples[a:b]).max()) / top, 3) if b > a else 0 for a, b in zip(edges, edges[1:])]


def model_config(model_id):
    snap = server._hf_home / "hub" / ("models--" + model_id.replace("/", "--")) / "snapshots"
    return json.loads(next(snap.glob("*/config.json")).read_text())


def quant_group(qwen, group):
    """One real group of 4-bit weights: its codes, scale and bias (first group of layer 0's q_proj)."""
    import mlx.core as mx

    layer = qwen.model.layers[0].self_attn.q_proj
    packed = [int(x) for x in layer.weight[0, : group // 8].tolist()]
    codes = [(word >> (4 * i)) & 0xF for word in packed for i in range(8)]
    scale, bias = float(layer.scales[0, 0].item()), float(layer.biases[0, 0].item())
    real = mx.dequantize(layer.weight[:1], layer.scales[:1], layer.biases[:1], group_size=group, bits=4)[0, :group]
    assert all(abs(c * scale + bias - float(v)) < 1e-2 for c, v in zip(codes, real.tolist()))
    return {"codes": codes, "scale": round(scale, 6), "bias": round(bias, 6)}


def translate_stats(text):
    """Token counts and rates for the same prompt server._translate builds."""
    from mlx_lm import stream_generate
    from mlx_lm.sample_utils import make_sampler

    model, tokenizer = server._load_translator()
    messages = [
        {"role": "system", "content": server._TRANSLATE_SYSTEM},
        {"role": "user", "content": f"Translate into English:\n\n{text}"},
    ]
    prompt = tokenizer.apply_chat_template(messages, add_generation_prompt=True, tokenize=False)
    last = None
    for last in stream_generate(
        model, tokenizer, prompt=prompt, max_tokens=min(1500, 96 + len(text) * 3), sampler=make_sampler(temp=0.0)
    ):
        pass
    return {
        "prompt_tokens": last.prompt_tokens,
        "prompt_tps": round(last.prompt_tps, 1),
        "gen_tokens": last.generation_tokens,
        "gen_tps": round(last.generation_tps, 1),
    }


def main():
    import mlx.core as mx

    tmp = Path(tempfile.mkdtemp(prefix="bench-"))
    hw = hardware()
    print(f"Benchmarking on {hw['chip']}, {hw['memory_gb']} GB, macOS {hw['macos']}", flush=True)

    # ---- load both models the way the server does at startup
    mx.reset_peak_memory()
    tts_load, model = timed(server._load_model)
    tts_resident = mx.get_active_memory()
    mx.reset_peak_memory()
    mt_load, (qwen, _tok) = timed(server._load_translator)
    both_resident = mx.get_active_memory()

    snap = server._hf_home / "hub" / ("models--" + server.TRANSLATOR_ID.replace("/", "--")) / "snapshots"
    quant = json.loads(next(snap.glob("*/config.json")).read_text()).get("quantization", {})
    bits, group = quant.get("bits", 4), quant.get("group_size", 64)
    k_params, k_bytes = weight_stats(model.parameters())
    q_params, q_bytes = weight_stats(qwen.parameters(), bits=bits)
    kcfg, qcfg = model_config(server.MODEL_ID), model_config(server.TRANSLATOR_ID)

    # ---- first requests after load include one-time setup (Metal kernels, voice file, G2P dictionaries)
    first_clip, _ = timed(server._synthesize, SENTENCES[1], VOICE, 1.0, tmp / "first.wav")
    first_translation, _ = timed(server._translate, SENTENCES[1])
    print(f"loaded in {tts_load:.1f}s + {mt_load:.1f}s; first clip {first_clip:.2f}s, first translation {first_translation:.2f}s", flush=True)

    # ---- speech: synthesis time against audio length
    mx.reset_peak_memory()
    tts_runs = []
    for i, text in enumerate(SENTENCES):
        times, audio = [], 0.0
        for r in range(RUNS):
            t, audio = timed(server._synthesize, text, VOICE, 1.0, tmp / f"s{i}-{r}.wav")
            times.append(t)
        synth = statistics.median(times)
        tts_runs.append({"chars": len(text), "audio_s": round(audio, 2), "synth_s": round(synth, 3), "x_realtime": round(audio / synth, 1)})
        print(f"  speech {len(text):4d} chars  {audio:6.2f}s audio in {synth:.3f}s  ({audio / synth:.0f}x real time)", flush=True)
    tts_peak = mx.get_peak_memory()

    speeds = []
    for speed in (0.5, 0.75, 1.0, 1.25, 1.5):
        t, audio = timed(server._synthesize, SENTENCES[3], VOICE, speed, tmp / f"speed-{speed}.wav")
        speeds.append({"speed": speed, "audio_s": round(audio, 2), "synth_s": round(t, 3)})

    # ---- translation: latency and token rates against input length
    mx.reset_peak_memory()
    mt_runs = []
    for text in SENTENCES:
        times, english = [], ""
        for _ in range(2):
            t, english = timed(server._translate, text)
            times.append(t)
        stats = translate_stats(text)
        mt_runs.append({"chars": len(text), "wall_s": round(min(times), 3), "english": english, **stats})
        print(f"  translate {len(text):4d} chars  {min(times):.2f}s  {stats['gen_tokens']} tokens at {stats['gen_tps']:.0f} tok/s", flush=True)
    mt_peak = mx.get_peak_memory()

    # ---- the homepage demo: real audio, real waveform, real translation
    demo_wav = tmp / "demo.wav"
    demo_synth, demo_audio = timed(server._synthesize, DEMO, VOICE, 1.0, demo_wav)
    demo_translate, demo_english = timed(server._translate, DEMO)
    samples, rate = read_wav(demo_wav)
    import jieba
    from misaki import zh

    words = list(jieba.cut(DEMO))  # the word split the speech model's G2P starts from
    phonemes = zh.ZHG2P()(DEMO)[0]
    _, tokenizer = server._load_translator()
    tokens = [tokenizer.decode([t]) for t in tokenizer.encode(demo_english)]
    MEDIA.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["afconvert", "-f", "m4af", "-d", "aac", "-b", "64000", str(demo_wav), str(MEDIA / "demo.m4a")], check=True
    )

    data = {
        "generated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "hardware": hw,
        "models": {
            "speech": {
                "id": server.MODEL_ID,
                "params": k_params,
                "weight_bytes": k_bytes,
                "disk_bytes": snapshot_bytes(server.MODEL_ID),
                "dtype": "bfloat16",
                "plbert_layers": kcfg["plbert"]["num_hidden_layers"],
                "plbert_hidden": kcfg["plbert"]["hidden_size"],
                "style_dim": kcfg["style_dim"],
                "upsample_rates": kcfg["istftnet"]["upsample_rates"],
                "istft_hop": kcfg["istftnet"]["gen_istft_hop_size"],
                "phoneme_vocab": kcfg["n_token"],
            },
            "translate": {
                "id": server.TRANSLATOR_ID,
                "params": q_params,
                "weight_bytes": q_bytes,
                "disk_bytes": snapshot_bytes(server.TRANSLATOR_ID),
                "bits": bits,
                "group_size": group,
                "bf16_bytes_derived": q_params * 2,
                "layers": qcfg["num_hidden_layers"],
                "hidden": qcfg["hidden_size"],
                "heads": qcfg["num_attention_heads"],
                "kv_heads": qcfg["num_key_value_heads"],
                "vocab": qcfg["vocab_size"],
                "group_example": quant_group(qwen, group),
            },
        },
        "load": {
            "speech_s": round(tts_load, 2),
            "translate_s": round(mt_load, 2),
            "speech_resident": tts_resident,
            "both_resident": both_resident,
        },
        "first": {"clip_s": round(first_clip, 2), "translation_s": round(first_translation, 2)},
        "speech": {"voice": VOICE, "runs": tts_runs, "speeds": speeds, "peak_bytes": tts_peak},
        "translate": {"runs": mt_runs, "peak_bytes": mt_peak},
        "demo": {
            "text": DEMO,
            "cells": server.to_cells(DEMO),
            "words": words,
            "phonemes": phonemes,
            "english": demo_english,
            "tokens": tokens,
            "sample_rate": rate,
            "audio": "media/demo.m4a",
            "duration_s": round(len(samples) / rate, 2),
            "synth_s": round(demo_synth, 3),
            "translate_s": round(demo_translate, 3),
            "voice": VOICE,
            "peaks": peaks(samples),
        },
    }
    (DOCS / "data.js").write_text(
        "// Measured by scripts/benchmark.py. Re-run it to refresh.\nwindow.BENCH = "
        + json.dumps(data, ensure_ascii=False, indent=1)
        + ";\n"
    )

    # ---- Markdown summary for the README
    s, m = data["speech"]["runs"], data["translate"]["runs"]
    print(f"\nMeasured on {hw['chip']} ({hw['gpu_cores']}-core GPU, {hw['memory_gb']} GB), macOS {hw['macos']}, MLX {hw['mlx']}\n")
    print("| Step | Result |\n| --- | --- |")
    print(f"| Load both models at startup | {tts_load + mt_load:.1f} s |")
    print(f"| Speak a short sentence ({s[3]['chars']} characters, {s[3]['audio_s']:.1f} s of audio) | {s[3]['synth_s']:.2f} s |")
    print(f"| Speak a paragraph ({s[-1]['chars']} characters, {s[-1]['audio_s']:.0f} s of audio) | {s[-1]['synth_s']:.2f} s |")
    print(f"| Translate a short sentence | {m[3]['wall_s']:.2f} s |")
    print(f"| Translation speed | {statistics.median(r['gen_tps'] for r in m):.0f} tokens/s |")
    print(f"| GPU memory with both models loaded | {both_resident / 1e9:.1f} GB |")
    print(f"| Models on disk | {(data['models']['speech']['disk_bytes'] + data['models']['translate']['disk_bytes']) / 1e9:.1f} GB |")
    print(f"\nWrote {DOCS / 'data.js'} and {MEDIA / 'demo.m4a'}")


if __name__ == "__main__":
    os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
    main()
