#!/usr/bin/env bash
set -euo pipefail

echo "This script assumes conda is installed and in PATH."
echo "Creating conda env 'vtt' with Python 3.10 and installing ffmpeg + av from conda-forge..."

conda create -n vtt python=3.10 -y
echo "Activate with: conda activate vtt"
cat <<'EOF'
After activating the env, run:

conda install -c conda-forge ffmpeg av -y
pip install --upgrade pip
pip install -r requirements.txt
python -m uvicorn main:app --reload
EOF

echo "Conda setup script finished."
