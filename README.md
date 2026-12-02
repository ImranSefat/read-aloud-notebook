# 念念 · Niànniàn

**[Homepage](https://imransefat.github.io/read-aloud-notebook/)** · [Setup](#setup) · [Troubleshooting](#troubleshooting) · [Local API](#local-api) · [MIT licence](LICENSE)

念 (niàn) means to read aloud, and to keep in mind. Niànniàn is a local web page
for practising Mandarin. Type Chinese, hear it spoken, see the pinyin and an
English translation, and keep every entry in a searchable history. A second tab
holds the 1,000 most-used spoken words, each one click away from its sound,
meaning and an example sentence.

Everything runs on your own Mac. Speech and translation run on its GPU, and no
text or audio is sent anywhere.

The [homepage](https://imransefat.github.io/read-aloud-notebook/) walks through how it works, with animated diagrams and
charts measured on a real Mac. It is `docs/index.html` in this repo and also
works opened straight from the file.

![The notebook in dark mode: a text box with a Chinese sentence typed in, and below it three history entries shown as practice-grid characters with pinyin and English translations](docs/screenshots/dark.png)

## Contents

- [How it works](#how-it-works)
- [Requirements](#requirements)
- [Setup](#setup)
- [Run](#run)
- [Using it](#using-it)
- [How fast it is](#how-fast-it-is)
- [Where your data lives](#where-your-data-lives)
- [Troubleshooting](#troubleshooting)
- [Under the hood](#under-the-hood)
- [Local API](#local-api)
- [Known limits](#known-limits)
- [Layout](#layout)
- [Contributing](#contributing)
- [Licence and credits](#licence-and-credits)

## How it works

1. Type a sentence and press **Read aloud** (or ⌘↵).
2. The audio plays, and the sentence joins your history as a row of practice-grid cells with pinyin above each character.
3. A moment later the English translation appears underneath.

Every entry stays in the history until you delete it, with its audio, voice, speed and time.

<table>
  <tr>
    <th>Light theme</th>
    <th>Narrow window</th>
  </tr>
  <tr>
    <td valign="top"><img src="docs/screenshots/light.png" width="520" alt="The same page in the light theme"></td>
    <td valign="top"><img src="docs/screenshots/phone.png" width="250" alt="The page at phone width, with the controls stacked and the characters wrapping onto more rows"></td>
  </tr>
</table>

### 1,000 common words

![The common words tab: a grid of word tiles with pinyin, characters and English, with one word opened to show its example sentence and a usage note](docs/screenshots/words.png)

The **1,000 common words** tab lists the words people say most, in frequency order, 100 at a time.

- Click a word to hear it. The tile shows its pinyin, characters and English meaning.
- The clicked word opens an example sentence with pinyin and English, which you can also play, plus a usage note where there is one.
- Search all 1,000 by characters, toneless pinyin or English.
- A few characters with more than one reading (好, 都, 还, 得 and others) are spoken inside a short phrase so you hear the reading the list means.
- Word audio uses the voice and speed you pick, is made on first click, and is cached in `data/cache/`. Clicking words does not add to your history.

The list lives in `static/words.json`. It is copied from the author's 开口说 study plan, so
edit it there and copy it across again rather than changing it here.

### What it does

- Speaks Chinese text with [Kokoro](https://huggingface.co/mlx-community/Kokoro-82M-bf16) (eight Mandarin voices, speed 0.5× to 1.5×).
- Shows each entry character by character in practice-grid cells with pinyin.
- Translates each entry to English with a local [Qwen2.5-3B](https://huggingface.co/mlx-community/Qwen2.5-3B-Instruct-4bit) model.
- Keeps every entry with its audio. Replay, download, edit and re-read, or delete.
- Searches history by characters, toneless pinyin (`yinhang` finds 银行) or English.
- Lists the 1,000 most-used spoken words with audio, meaning and an example each.
- Light and dark themes.

## Requirements

- **A Mac with Apple Silicon** (M1 or later). The models run on [MLX](https://github.com/ml-explore/mlx), which does not run on Intel Macs, Linux or Windows. To check, run `sysctl -n machdep.cpu.brand_string`. It should print something like `Apple M2`.
- **Python 3.12**, built for Apple Silicon. Check with:

  ```bash
  python3 --version                                          # Python 3.12.x
  python3 -c "import platform; print(platform.machine())"    # arm64
  ```

  If you don't have it, `brew install python@3.12` installs one (then use `python3.12` in the commands below), or use [pyenv](https://github.com/pyenv/pyenv). If the second command prints `x86_64`, that Python runs under Rosetta and MLX will not install. Use a Homebrew Python from `/opt/homebrew` instead.
- **About 3 GB of disk**: 2.1 GB for the two models, downloaded from Hugging Face on first start, and about 0.8 GB for the Python packages.
- **Optional:** the Kaiti SC font, for brush-style characters. It ships with macOS but is downloaded on demand. Open Font Book, search for "Kaiti SC" and click Download. Without it the page falls back to Songti, which works but looks like print.

## Setup

```bash
git clone https://github.com/ImranSefat/read-aloud-notebook
cd read-aloud-notebook
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt
```

Upgrade pip first: the pip that comes with Python 3.12's `venv` can't read `mlx-audio`'s package metadata. If `python3 --version` is not 3.12, create the environment with `python3.12 -m venv .venv` instead.

## Run

```bash
.venv/bin/python server.py
```

Then open <http://localhost:8765>. To stop it, press Ctrl+C in that terminal.

On macOS you can also double-click `start.command`, which starts the server and opens the page. Do the setup first, because it uses `.venv`. The first time, macOS may refuse to open it. Right-click it and choose **Open**, or run `chmod +x start.command` if it says permission denied.

Set `PORT` to use a different port: `PORT=9000 .venv/bin/python server.py`.

### The first start

- The server downloads both models into the Hugging Face cache (`~/.cache/huggingface/hub`): Kokoro (0.36 GB) and Qwen (1.75 GB). Your first **Read aloud** waits for that download, so it can take a minute or more depending on your connection. Leave the terminal open while it downloads.
- Once both models are fully downloaded, the server switches the Hugging Face library to offline mode by itself (`HF_HUB_OFFLINE=1`), so later starts never touch the network.
- Each start loads both models in the background, which takes a second or two, so the first click is quick. The very first clip after a start also spends a moment setting up the GPU kernels.

## Using it

- **Read aloud:** type or paste up to 2,000 characters, pick a voice and speed, then press the button or ⌘↵.
- **History:** every entry shows the characters with pinyin, the English and the time. Play it again, **Download** the WAV, or **Delete** it (it asks "Delete for good?" first, and can't be undone). **Edit and re-read** puts the text back in the box with its voice and speed, so you can change it and read it again as a new entry.
- **Search** the history by characters, toneless pinyin (`yinhang` finds 银行) or English.
- **1,000 common words:** see [above](#1000-common-words).
- **Theme:** the button under the title switches between light and dark, and the page remembers your choice.

## How fast it is

Measured on an Apple M5 Pro (20-core GPU, 48 GB), macOS 26.7.3, MLX 0.32.5:

| Step | Result |
| --- | --- |
| Load both models at startup | 0.9 s |
| Speak a short sentence (18 characters, 5.2 s of audio) | 0.14 s |
| Speak a paragraph (100 characters, 21 s of audio) | 0.52 s |
| Translate a short sentence | 0.19 s |
| Translation speed | 138 tokens/s |
| GPU memory with both models loaded | 2.1 GB |
| Models on disk | 2.1 GB |

Speech comes out about 36 times faster than it plays. To measure your own Mac, stop the server (both use the GPU) and run:

```bash
.venv/bin/python scripts/benchmark.py
```

It calls the same functions the server uses, prints a table like the one above, and rewrites `docs/data.js` and `docs/media/demo.m4a`, which the homepage draws its charts and demo from.

## Where your data lives

| Path | Contents |
| --- | --- |
| `data/history.db` | Every text you typed, with voice, speed, time and translation (SQLite) |
| `data/audio/` | One WAV file per entry |
| `data/cache/` | Audio for common words and their examples, safe to delete |
| `~/.cache/huggingface/hub/` | The two models (set `HF_HOME` to keep them somewhere else) |

The whole `data/` folder is ignored by git.

- **Back up:** copy the `data/` folder somewhere safe.
- **Start fresh:** stop the server and delete `data/`. It is recreated, empty, on the next start.
- **Uninstall:** delete the project folder, then the models:

  ```bash
  rm -rf ~/.cache/huggingface/hub/models--mlx-community--Kokoro-82M-bf16 \
         ~/.cache/huggingface/hub/models--mlx-community--Qwen2.5-3B-Instruct-4bit
  ```

## Troubleshooting

**`Address already in use`.** Something else is on port 8765, usually another copy of the notebook. Find it with `lsof -iTCP:8765 -sTCP:LISTEN` and stop it, or start on another port with `PORT=9000`.

**`start.command` says `.venv/bin/python: No such file or directory`.** Do the [setup](#setup) first.

**`pip install` fails with `InvalidVersion: 'stt'`.** Your pip is too old to read `mlx-audio`'s metadata. Run `.venv/bin/pip install --upgrade pip`, then install the requirements again.

**`pip install` fails on `mlx`, or says there is no matching distribution.** Your Python is not an Apple Silicon build. Check `python3 -c "import platform; print(platform.machine())"`. It must print `arm64`. Delete `.venv` and recreate it with an arm64 Python.

**The first Read aloud takes a long time.** The models are downloading. Watch the terminal. Later clicks take a fraction of a second.

**A model fails to load after an interrupted download.** Delete that model's folder in `~/.cache/huggingface/hub/` (the names are in the uninstall command above), make sure you are online, and start the server again. Offline mode only switches on once both models are complete.

**Characters look like print, not brush strokes.** Kaiti SC is not installed. See the optional step under [Requirements](#requirements), then reload the page.

**An entry says "Could not translate this."** Click **Try again**. If it keeps failing, the reason is printed in the terminal.

**"Can't reach the notebook server."** The terminal running `server.py` was closed or stopped. Start it again; your history is still in `data/`.

## Under the hood

- One Python process. A standard-library `ThreadingHTTPServer` serves the page and a small JSON API on `127.0.0.1`.
- Every model job, speech or translation, goes to a single worker thread, because MLX expects a model to be loaded and used on the same thread. Jobs take turns on the GPU.
- **Speech:** [misaki](https://github.com/hexgrad/misaki) splits the text into words with jieba and turns them into phonemes with tones. Kokoro-82M (bf16, 0.33 GB) then predicts each phoneme's length, pitch and loudness, and its vocoder draws the whole waveform at once at 24 kHz. The result is saved as a WAV.
- **Translation:** Qwen2.5-3B-Instruct, quantized to 4 bits (1.7 GB instead of 6.2 GB at 16 bits), with greedy decoding. It writes one token at a time, and each token reads every weight from memory, which is why the 4-bit version matters.
- **Unified memory:** on Apple Silicon the CPU and GPU share one pool of memory, so the models load once and the GPU reads them in place.
- **Storage:** SQLite for entries and translations, and a WAV per entry.

The homepage (`docs/index.html`) walks through all of this with animated diagrams and the benchmark charts.

## Local API

The page talks to the server through these endpoints, and you can script against them too. They only answer on `127.0.0.1`.

| Method | Path | What it does |
| --- | --- | --- |
| `GET` | `/api/voices` | The eight voices |
| `GET` | `/api/history` | Every entry, newest first |
| `POST` | `/api/speak` | Body `{"text", "voice", "speed"}`. Speaks the text, saves it as a new entry and returns it |
| `POST` | `/api/translate/<id>` | Translates an entry (saved, so later calls are instant) |
| `DELETE` | `/api/history/<id>` | Deletes an entry and its audio |
| `GET` | `/audio/<id>.wav` | An entry's audio |
| `GET` | `/api/say?text=&voice=&speed=` | Speech for up to 200 characters without saving to history (cached in `data/cache/`) |
| `GET` | `/words.json` | The 1,000-word list |

```bash
curl -s -X POST localhost:8765/api/speak -H 'Content-Type: application/json' \
  -d '{"text": "你好，很高兴认识你", "voice": "zf_xiaobei", "speed": 1}'
```

Voices: `zf_xiaobei`, `zf_xiaoni`, `zf_xiaoxiao`, `zf_xiaoyi`, `zm_yunjian`, `zm_yunxi`, `zm_yunxia`, `zm_yunyang`. Speed runs from 0.5 to 1.5.

## Known limits

- Translations are good for everyday sentences and unreliable for idioms (chengyu) and literary phrases.
- Pinyin is the dictionary reading per character and does not show tone sandhi. (The voice does apply it.)
- The server listens on `127.0.0.1` only and has no login. Do not expose it to a network as is.

## Layout

- `server.py`: the HTTP server, speech generation, translation and storage (standard library plus MLX).
- `static/index.html`: the whole page, with styles and script inline.
- `static/words.json`: the 1,000-word list with pinyin, English, examples and notes.
- `start.command`: double-click launcher for macOS.
- `scripts/benchmark.py`: measures speech and translation on your Mac and writes the homepage data.
- `docs/index.html`: the project homepage, self-contained, ready for GitHub Pages from `/docs`.
- `docs/data.js`, `docs/media/`: measurements and the demo clip the homepage uses.
- `docs/fonts/`: a subset of [LXGW WenKai](https://github.com/lxgw/LxgwWenKai) for the homepage, under the SIL Open Font License (`OFL.txt`).
- `docs/screenshots/`: the screenshots in this README and on the homepage.
- `docs/social.png`: the preview image shown when the homepage link is shared.
- `PRODUCT.md`: product context used for design work.
- `LICENSE`: MIT, for the code and content in this repo.

## Contributing

Bug reports, bad translations and pull requests are welcome. Open an
[issue](https://github.com/ImranSefat/read-aloud-notebook/issues) with the text
you typed, the voice and what you expected.

- The app is two files: `server.py` (standard library plus MLX) and
  `static/index.html` (styles and script inline). There is no build step.
- After changing anything in the speech or translation path, run
  `.venv/bin/python scripts/benchmark.py` with the server stopped. It refreshes
  the numbers in this README's [speed table](#how-fast-it-is) (copy them across)
  and on the homepage (automatic).
- Keep the server bound to `127.0.0.1`. It has no login.

## Licence and credits

The code and content in this repository are under the [MIT licence](LICENSE).

The app downloads two models on first start. They are not part of this repo and
keep their own licences:

| Model | Used for | Licence |
| --- | --- | --- |
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) ([MLX conversion](https://huggingface.co/mlx-community/Kokoro-82M-bf16)) | Speech | Apache-2.0 |
| [Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) ([MLX 4-bit](https://huggingface.co/mlx-community/Qwen2.5-3B-Instruct-4bit)) | Translation | [Qwen Research License](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE), non-commercial |

If you want to use Niànniàn commercially, swap the translator for a model whose
licence allows it. For example, Qwen2.5-1.5B-Instruct and Qwen2.5-7B-Instruct are
Apache-2.0 and have MLX 4-bit builds (`mlx-community/Qwen2.5-1.5B-Instruct-4bit`,
`mlx-community/Qwen2.5-7B-Instruct-4bit`). Change `TRANSLATOR_ID` in `server.py`.
Neither has been tested with this app.

Built with [MLX](https://github.com/ml-explore/mlx), [mlx-audio](https://github.com/Blaizzy/mlx-audio)
and [mlx-lm](https://github.com/ml-explore/mlx-lm) (MIT), and [misaki](https://github.com/hexgrad/misaki)
(Apache-2.0) for Chinese text-to-phonemes. The homepage sets its characters in a
subset of [LXGW WenKai](https://github.com/lxgw/LxgwWenKai), under the SIL Open
Font License ([`docs/fonts/OFL.txt`](docs/fonts/OFL.txt)).
