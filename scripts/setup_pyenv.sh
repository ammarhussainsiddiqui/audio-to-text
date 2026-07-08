#!/usr/bin/env bash
set -euo pipefail

echo "Installing system dependencies (Homebrew required)..."
brew update
brew install pkg-config ffmpeg pyenv

PY_VERSION=3.11.6
echo "Ensuring Python $PY_VERSION is installed via pyenv..."
if ! pyenv versions --bare | grep -q "^${PY_VERSION}$"; then
  pyenv install ${PY_VERSION}
fi
pyenv local ${PY_VERSION}

echo "Creating virtualenv .venv using Python $(pyenv which python)..."
python -m venv .venv

cat <<'EOF'
Next steps (run these in your shell):

source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
python -m pip install cython
pip install -r requirements.txt
python -m uvicorn main:app --reload
EOF

echo "Setup script finished. Follow the printed next steps."
