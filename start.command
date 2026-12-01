#!/bin/zsh
# Double-click this file (or run ./start.command) to start the notebook.
cd "$(dirname "$0")"
(sleep 2 && open "http://localhost:8765") &
exec .venv/bin/python server.py
