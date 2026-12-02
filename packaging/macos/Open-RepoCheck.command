#!/bin/sh
cd "$(dirname "$0")" || exit 1
export PATH="$HOME/.local/bin:/opt/homebrew/bin:/usr/local/bin:$PATH"
if ! command -v uv >/dev/null 2>&1; then
  echo "Install uv first. See QUICKSTART.txt in this folder."
  printf 'Press Return to close. '
  read -r answer
  exit 1
fi
if [ "$#" -eq 0 ]; then set -- python-hyper/h11 --saved --tui; fi
if [ ! -x .venv/bin/repocheck ]; then
  uv sync --locked --no-dev || exit 1
fi
exec .venv/bin/repocheck "$@"
