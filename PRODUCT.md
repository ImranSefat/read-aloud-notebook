# Product

<!-- impeccable:product-schema 1 -->

> Inferred from the README, `server.py` and `static/index.html` on 2026-12-02. The owner delegated these decisions ("this is your project") instead of an interview, so treat anything not in the code as an assumption to confirm.

## Platform

web

## Users

People learning Mandarin who want to hear, see and keep the sentences they practise. They type a sentence they met in class, in a show or in conversation, listen to it, read the pinyin and English, and come back to it later. They run it on their own Apple Silicon Mac. (Inferred: the owner is the first user.)

## Product Purpose

A local read-aloud notebook. Type Chinese and the page speaks it, shows each character in a practice-grid cell with pinyin, adds an English translation about a second later, and keeps every entry with its audio in a searchable history. A second tab lists the 1,000 most common spoken words, each with audio, meaning and an example sentence. Success is a learner reading aloud daily, with a history worth scrolling back through.

## Positioning

Everything runs on the learner's own Mac. Speech (Kokoro-82M) and translation (Qwen2.5-3B, 4-bit) run on the Mac's GPU through MLX. No account, no network after the first model download, nothing typed ever leaves the machine.

## Operating Context

Started with `start.command` or `.venv/bin/python server.py`, then used in a browser at `localhost:8765`, usually beside other study material. Data lives in `data/` (SQLite history, WAV files, a word-audio cache).

## Capabilities and Constraints

- Apple Silicon only (MLX). Python 3.12 tested. 2.1 GB of models, downloaded on first run.
- Eight Mandarin voices, speed 0.5× to 1.5×. Pinyin is the dictionary reading per character, without tone sandhi.
- Translations are good for everyday sentences, unreliable for idioms and literary text.
- Listens on 127.0.0.1 only, no login.

## Brand Commitments

- Name: 念念 (Niànniàn), chosen by the owner on 2026-12-02 to replace 朗读本 "Read-aloud notebook". 念 means both "read aloud" and "keep in mind", the app's two jobs. The repo keeps the name read-aloud-notebook.
- Voice: plain, short sentences, second person ("Type Chinese, hear it, read the English, keep it.").
- The practice-grid cell (田字格) with pinyin above is the device the whole interface is built from.

## Evidence on Hand

- Screenshots in `docs/screenshots/` (dark, light, phone, words).
- Real measurements from `scripts/benchmark.py`, written to `docs/data.js`, plus a real spoken demo clip in `docs/media/demo.m4a`.
- No users, testimonials, downloads or press. Do not invent any.

## Product Principles

1. Local first: nothing a learner types leaves their machine.
2. The character is the unit: every view returns to the cell with its pinyin.
3. Hear it now, read it a moment later: audio first, translation follows.
4. Keep everything: an entry stays until the learner deletes it.

## Accessibility & Inclusion

Keyboard use (⌘↵ to read aloud), visible focus, light and dark themes, reduced-motion support. No stated standard beyond that.
