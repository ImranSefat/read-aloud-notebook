# 朗读本 · Read-aloud notebook

A local web page for practising Mandarin. Type Chinese, hear it spoken, see the
pinyin and an English translation, and keep every entry in a searchable history.

Everything runs on your own Mac. No text or audio is sent anywhere.

![The notebook in dark mode: a text box with a Chinese sentence typed in, and below it three history entries shown as practice-grid characters with pinyin and English translations](docs/screenshots/dark.png)

## How it works

1. Type a sentence and press **Read aloud** (or ⌘↵).
2. The audio plays, and the sentence joins your history as a row of practice-grid cells with pinyin above each character.
3. About a second later the English translation appears underneath.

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

## What it does

- Speaks Chinese text with [Kokoro](https://huggingface.co/mlx-community/Kokoro-82M-bf16) (eight Mandarin voices, speed 0.5× to 1.5×).
- Shows each entry character by character in practice-grid cells with pinyin.
- Translates each entry to English with a local [Qwen2.5-3B](https://huggingface.co/mlx-community/Qwen2.5-3B-Instruct-4bit) model.
- Keeps every entry with its audio. Replay, download, edit and re-read, or delete.
- Searches history by characters, toneless pinyin (`yinhang` finds 银行) or English.
- Light and dark themes.

## Requirements

- A Mac with Apple Silicon. The models run on [MLX](https://github.com/ml-explore/mlx), which does not run on Intel Macs, Linux or Windows.
- Python 3.12.
- About 2.5 GB of disk for the two models, downloaded from Hugging Face on first run.

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

## Run

```bash
.venv/bin/python server.py
```

Then open <http://localhost:8765>. On macOS you can also double-click
`start.command`, which starts the server and opens the page.

The first run downloads the models, so the first clip and the first translation
take a while. After that the server works offline.

Set `PORT` to use a different port: `PORT=9000 .venv/bin/python server.py`.

## Where your data lives

| Path | Contents |
| --- | --- |
| `data/history.db` | Every text you typed, with voice, speed, time and translation (SQLite) |
| `data/audio/` | One WAV file per entry |

Both are ignored by git. Back up the `data/` folder if you want to keep your history.

## Known limits

- Translations are good for everyday sentences and unreliable for idioms (chengyu) and literary phrases.
- Pinyin is the dictionary reading per character and does not show tone sandhi.
- The server listens on `127.0.0.1` only and has no login. Do not expose it to a network as is.

## Layout

- `server.py`: the HTTP server, speech generation, translation and storage (standard library plus MLX).
- `static/index.html`: the whole page, with styles and script inline.
