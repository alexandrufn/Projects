#!/bin/sh
# macOS / Linux launcher (the app is developed and tested on Windows; this path is best-effort).
cd "$(dirname "$0")" || exit 1
if ! python3 -c "import sys, tkinter; sys.exit(0 if sys.version_info >= (3, 10) else 1)" 2>/dev/null; then
  echo "Python 3.10+ with Tkinter is required."
  echo "macOS: brew install python-tk    Debian/Ubuntu: sudo apt install python3-tk"
  exit 1
fi
exec python3 app.py
