// Measured by scripts/benchmark.py. Re-run it to refresh.
window.BENCH = {
 "generated": "2026-12-02T02:52:52+00:00",
 "hardware": {
  "chip": "Apple M5 Pro",
  "memory_gb": 48,
  "gpu_cores": 20,
  "macos": "26.7.3",
  "python": "3.12.6",
  "mlx": "0.32.5",
  "mlx_audio": "0.6.9",
  "mlx_lm": "0.32.2"
 },
 "models": {
  "speech": {
   "id": "mlx-community/Kokoro-82M-bf16",
   "params": 81763410,
   "weight_bytes": 327053640,
   "disk_bytes": 355322783,
   "dtype": "bfloat16",
   "plbert_layers": 12,
   "plbert_hidden": 768,
   "style_dim": 128,
   "upsample_rates": [
    10,
    6
   ],
   "istft_hop": 5,
   "phoneme_vocab": 178
  },
  "translate": {
   "id": "mlx-community/Qwen2.5-3B-Instruct-4bit",
   "params": 3085938688,
   "weight_bytes": 1736187904,
   "disk_bytes": 1747849050,
   "bits": 4,
   "group_size": 64,
   "bf16_bytes_derived": 6171877376,
   "layers": 36,
   "hidden": 2048,
   "heads": 16,
   "kv_heads": 2,
   "vocab": 151936,
   "group_example": {
    "codes": [
     5,
     0,
     7,
     14,
     10,
     6,
     15,
     3,
     12,
     8,
     0,
     7,
     6,
     5,
     14,
     10,
     4,
     1,
     2,
     8,
     9,
     5,
     12,
     10,
     3,
     5,
     7,
     9,
     8,
     7,
     2,
     8,
     4,
     5,
     4,
     2,
     7,
     1,
     12,
     11,
     11,
     5,
     4,
     4,
     8,
     8,
     10,
     9,
     11,
     11,
     11,
     5,
     12,
     11,
     7,
     5,
     15,
     14,
     5,
     2,
     13,
     7,
     6,
     9
    ],
    "scale": 0.005493,
    "bias": -0.043945
   }
  }
 },
 "load": {
  "speech_s": 0.13,
  "translate_s": 0.76,
  "speech_resident": 327251360,
  "both_resident": 2063455648
 },
 "first": {
  "clip_s": 0.6,
  "translation_s": 0.15
 },
 "speech": {
  "voice": "zf_xiaobei",
  "runs": [
   {
    "chars": 3,
    "audio_s": 2.1,
    "synth_s": 0.06,
    "x_realtime": 35.1
   },
   {
    "chars": 7,
    "audio_s": 2.98,
    "synth_s": 0.094,
    "x_realtime": 31.6
   },
   {
    "chars": 16,
    "audio_s": 4.92,
    "synth_s": 0.142,
    "x_realtime": 34.7
   },
   {
    "chars": 18,
    "audio_s": 5.17,
    "synth_s": 0.142,
    "x_realtime": 36.4
   },
   {
    "chars": 28,
    "audio_s": 7.7,
    "synth_s": 0.193,
    "x_realtime": 39.8
   },
   {
    "chars": 49,
    "audio_s": 11.65,
    "synth_s": 0.289,
    "x_realtime": 40.4
   },
   {
    "chars": 100,
    "audio_s": 20.65,
    "synth_s": 0.52,
    "x_realtime": 39.7
   }
  ],
  "speeds": [
   {
    "speed": 0.5,
    "audio_s": 10.38,
    "synth_s": 0.229
   },
   {
    "speed": 0.75,
    "audio_s": 7.15,
    "synth_s": 0.168
   },
   {
    "speed": 1.0,
    "audio_s": 5.17,
    "synth_s": 0.137
   },
   {
    "speed": 1.25,
    "audio_s": 4.4,
    "synth_s": 0.12
   },
   {
    "speed": 1.5,
    "audio_s": 3.1,
    "synth_s": 0.097
   }
  ],
  "peak_bytes": 4991119757
 },
 "translate": {
  "runs": [
   {
    "chars": 3,
    "wall_s": 0.061,
    "english": "Hello.",
    "prompt_tokens": 74,
    "prompt_tps": 1888.4,
    "gen_tokens": 3,
    "gen_tps": 202.0
   },
   {
    "chars": 7,
    "wall_s": 0.097,
    "english": "The weather is very good today.",
    "prompt_tokens": 76,
    "prompt_tps": 1895.1,
    "gen_tokens": 8,
    "gen_tps": 148.2
   },
   {
    "chars": 16,
    "wall_s": 0.158,
    "english": "I work at the bank, and I learned three new words today.",
    "prompt_tokens": 83,
    "prompt_tps": 1999.7,
    "gen_tokens": 15,
    "gen_tps": 138.8
   },
   {
    "chars": 18,
    "wall_s": 0.192,
    "english": "I want to go for a walk in the park tomorrow, would you like to come along?",
    "prompt_tokens": 82,
    "prompt_tps": 2002.6,
    "gen_tokens": 20,
    "gen_tps": 138.4
   },
   {
    "chars": 28,
    "wall_s": 0.239,
    "english": "I wake up at seven in the morning every day and drink a cup of coffee before taking the subway to go to work.",
    "prompt_tokens": 91,
    "prompt_tps": 2116.0,
    "gen_tokens": 26,
    "gen_tps": 136.7
   },
   {
    "chars": 49,
    "wall_s": 0.368,
    "english": "On weekends, we went to a newly opened restaurant, the food was delicious and not expensive, and the waiter even gave us a plate of fruit. Next time, I want to bring my parents there together.",
    "prompt_tokens": 105,
    "prompt_tps": 2383.9,
    "gen_tokens": 43,
    "gen_tps": 136.1
   },
   {
    "chars": 100,
    "wall_s": 0.632,
    "english": "The hardest part of learning Chinese is not the characters but the tones. The same syllable can mean completely different things with different tones. So I would read aloud for twenty minutes every day, listen to my own pronunciation, and compare it with the recording. Gradually, I found that my speech became more natural, and my friends also noticed that my Chinese had improved a lot.",
    "prompt_tokens": 131,
    "prompt_tps": 2466.6,
    "gen_tokens": 77,
    "gen_tps": 133.6
   }
  ],
  "peak_bytes": 2361318136
 },
 "demo": {
  "text": "明天我想去公园散步，你要不要一起来？",
  "cells": [
   {
    "c": "明",
    "p": "míng"
   },
   {
    "c": "天",
    "p": "tiān"
   },
   {
    "c": "我",
    "p": "wǒ"
   },
   {
    "c": "想",
    "p": "xiǎng"
   },
   {
    "c": "去",
    "p": "qù"
   },
   {
    "c": "公",
    "p": "gōng"
   },
   {
    "c": "园",
    "p": "yuán"
   },
   {
    "c": "散",
    "p": "sàn"
   },
   {
    "c": "步",
    "p": "bù"
   },
   {
    "c": "，",
    "p": ""
   },
   {
    "c": "你",
    "p": "nǐ"
   },
   {
    "c": "要",
    "p": "yào"
   },
   {
    "c": "不",
    "p": "bù"
   },
   {
    "c": "要",
    "p": "yào"
   },
   {
    "c": "一",
    "p": "yì"
   },
   {
    "c": "起",
    "p": "qǐ"
   },
   {
    "c": "来",
    "p": "lái"
   },
   {
    "c": "？",
    "p": ""
   }
  ],
  "words": [
   "明天",
   "我",
   "想",
   "去",
   "公园",
   "散步",
   "，",
   "你",
   "要",
   "不要",
   "一",
   "起来",
   "？"
  ],
  "phonemes": "mi↗ŋtʰjɛ→n wo↓ ɕja↓ŋ ʨʰy↘ kʊ→ŋɥɛ↗n sa↘npu↘, ni↓ jau↘ pu↗jau↘ i→ ʨʰi↓lai↗?",
  "english": "I want to go for a walk in the park tomorrow, would you like to come along?",
  "tokens": [
   "I",
   " want",
   " to",
   " go",
   " for",
   " a",
   " walk",
   " in",
   " the",
   " park",
   " tomorrow",
   ",",
   " would",
   " you",
   " like",
   " to",
   " come",
   " along",
   "?"
  ],
  "sample_rate": 24000,
  "audio": "media/demo.m4a",
  "duration_s": 5.17,
  "synth_s": 0.139,
  "translate_s": 0.192,
  "voice": "zf_xiaobei",
  "peaks": [
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.009,
   0.353,
   0.601,
   0.752,
   0.692,
   0.579,
   0.398,
   0.365,
   0.281,
   0.263,
   0.153,
   0.266,
   0.406,
   0.683,
   0.679,
   0.631,
   0.557,
   0.475,
   0.405,
   0.419,
   0.567,
   0.632,
   0.561,
   0.55,
   0.212,
   0.238,
   0.37,
   0.494,
   0.321,
   0.239,
   0.155,
   0.138,
   0.126,
   0.107,
   0.139,
   0.159,
   0.122,
   0.264,
   0.269,
   0.288,
   0.157,
   0.038,
   0.365,
   0.617,
   0.611,
   0.41,
   0.418,
   0.38,
   0.384,
   0.396,
   0.339,
   0.289,
   0.205,
   0.214,
   0.207,
   0.145,
   0.228,
   0.147,
   0.415,
   0.413,
   0.459,
   0.464,
   0.401,
   0.329,
   0.236,
   0.186,
   0.272,
   0.298,
   0.274,
   0.269,
   0.279,
   0.164,
   0.049,
   0.005,
   0.003,
   0.001,
   0.001,
   0.001,
   0.001,
   0.001,
   0.005,
   0.231,
   0.346,
   0.371,
   0.34,
   0.266,
   0.275,
   0.57,
   0.664,
   0.953,
   1.0,
   0.928,
   0.762,
   0.49,
   0.128,
   0.017,
   0.044,
   0.152,
   0.183,
   0.249,
   0.328,
   0.512,
   0.691,
   0.87,
   0.963,
   0.805,
   0.596,
   0.367,
   0.273,
   0.2,
   0.217,
   0.255,
   0.263,
   0.141,
   0.17,
   0.259,
   0.217,
   0.198,
   0.174,
   0.195,
   0.162,
   0.175,
   0.12,
   0.172,
   0.178,
   0.184,
   0.164,
   0.178,
   0.163,
   0.132,
   0.04,
   0.005,
   0.001,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0,
   0.0
  ]
 }
};
