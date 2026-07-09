# Audio-to-Text Transcription Server

A production-ready FastAPI server that transcribes audio files (MP3, OGG, WAV, M4A, FLAC, etc.) into text using OpenAI's Whisper model via `faster-whisper`.

## 🚀 Features

- ✅ **Multi-format audio support** (MP3, OGG, WAV, M4A, FLAC, etc.)
- ✅ **Fast transcription** using `faster-whisper` (optimized Whisper implementation)
- ✅ **Auto-conversion** to 16kHz mono WAV via ffmpeg for best accuracy
- ✅ **Language detection** - automatically detects spoken language
- ✅ **Debug endpoint** for form troubleshooting
- ✅ **REST API** with JSON responses
- ✅ **Lazy model loading** - downloads model on first request
- ✅ **Cross-platform** - works on macOS, Linux, Windows

## 📋 Prerequisites

### macOS (Recommended)
- **macOS 10.15+**
- **Python 3.11+** (via [pyenv](https://github.com/pyenv/pyenv))
- **Homebrew** (for system dependencies)

### Linux
- **Python 3.11+**
- **apt/yum** package manager

### All Platforms
- **ffmpeg** - for audio format conversion
- **pkg-config** - for building native dependencies

## 🔧 Installation

### 1. Clone/Download Project
```bash
cd /path/to/voice-to-text
```

### 2. Install System Dependencies

**macOS:**
```bash
brew install ffmpeg pkg-config pyenv
```

**Ubuntu/Debian:**
```bash
sudo apt-get install -y ffmpeg libavformat-dev libavcodec-dev libavdevice-dev libavutil-dev libavfilter-dev libswscale-dev libswresample-dev
```

**CentOS/RHEL:**
```bash
sudo yum install -y ffmpeg ffmpeg-devel pkg-config
```

### 3. Set Up Python Environment

**macOS with pyenv (Recommended):**
```bash
eval "$(pyenv init -)"
pyenv install 3.11.6
pyenv local 3.11.6

python -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip setuptools wheel
python -m pip install cython
pip install -e ".[server]"
```

**Linux or using system Python:**
```bash
python3.11 -m venv .venv
source .venv/bin/activate

pip install --upgrade pip setuptools wheel
pip install cython
pip install -e ".[server]"
```

## 📦 Use as a Library

Install just the core (no FastAPI/uvicorn) to call transcription directly from your own code:

```bash
pip install .
```

```python
from audio_to_text import transcribe_file, transcribe_bytes

result = transcribe_file("audio.mp3")
print(result["language"], result["text"])

with open("audio.mp3", "rb") as f:
    result = transcribe_bytes(f.read(), suffix=".mp3")
```

## 🏃 Running the Server

### Local Development
```bash
# Activate venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows

# Start server (any of these work)
audio-to-text-server
python -m audio_to_text
python -m uvicorn main:app --port 8000

# Server will be available at: http://127.0.0.1:8000
```

### Production Deployment
```bash
# Using gunicorn + uvicorn (recommended for production)
pip install gunicorn

gunicorn main:app \
  --workers 4 \
  --worker-class uvicorn.workers.UvicornWorker \
  --bind 0.0.0.0:8000 \
  --timeout 300 \
  --access-logfile - \
  --error-logfile -
```

### Docker (Optional)
```bash
# Build
docker build -t voice-to-text .

# Run
docker run -p 8000:8000 voice-to-text
```

## 📡 API Documentation

### Endpoints

#### 1. **GET /** - Health Check
```bash
curl http://127.0.0.1:8000/
```

**Response:**
```json
{
  "status": "ok",
  "service": "audio-transcribe"
}
```

---

#### 2. **POST /transcribe** - Transcribe Audio
Upload an audio file to transcribe.

**Request:**
```bash
curl -X POST "http://127.0.0.1:8000/transcribe" \
  -F "file=@/path/to/audio.mp3"
```

**Form Parameters:**
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `file` | FILE | ✅ Yes | Audio file (MP3, OGG, WAV, M4A, FLAC, etc.) |

**Response (Success - 200):**
```json
{
  "filename": "audio.mp3",
  "language": "en",
  "text": "The transcribed audio content goes here..."
}
```

**Response (Error - 400):**
```json
{
  "detail": "No file uploaded"
}
```

**Response (Error - 500):**
```json
{
  "detail": "ffmpeg failed to convert the file"
}
```

---

#### 3. **POST /debug** - Debug Form Upload
Test if your form is sending files correctly.

**Request:**
```bash
curl -X POST "http://127.0.0.1:8000/debug" \
  -F "file=@/path/to/audio.mp3"
```

**Response (File received):**
```json
{
  "status": "received",
  "filename": "audio.mp3",
  "content_type": "audio/mpeg",
  "size_bytes": 12345,
  "hint": "File received correctly! Try /transcribe now"
}
```

**Response (File not received):**
```json
{
  "error": "No file received",
  "hint": "Make sure type is FILE, not TEXT"
}
```

## ⚙️ Configuration

### Environment Variables

Set these to customize behavior:

```bash
# Whisper model size (default: base)
# Options: tiny, base, small, medium, large
export WHISPER_MODEL=base

# Compute type (default: int8)
# Options: int8, int16, float16, float32
export WHISPER_COMPUTE_TYPE=int8

# HuggingFace cache directory (optional)
export HF_HOME=/path/to/cache
```

**Example - Using larger model:**
```bash
WHISPER_MODEL=small python -m uvicorn main:app --port 8000
```

### Model Sizes & Performance

| Model | Size | RAM | Speed | Accuracy |
|-------|------|-----|-------|----------|
| `tiny` | 39M | 1GB | ⚡ Fast | ⭐⭐ |
| `base` | 140M | 2GB | ⚡⚡ | ⭐⭐⭐ |
| `small` | 244M | 3GB | ⚡⚡⚡ | ⭐⭐⭐⭐ |
| `medium` | 769M | 6GB | ⚡⚡⚡⚡ | ⭐⭐⭐⭐⭐ |
| `large` | 1.5GB | 10GB | ⚡⚡⚡⚡⚡ | ⭐⭐⭐⭐⭐ |

## 🧪 Testing

### Using curl
```bash
# Test with a local audio file
curl -X POST "http://127.0.0.1:8000/transcribe" \
  -F "file=@/Users/ammarsiddiqui/Desktop/audio.ogg"

# Pretty-print JSON response
curl -X POST "http://127.0.0.1:8000/transcribe" \
  -F "file=@audio.mp3" | python -m json.tool
```

### Using Python (requests)
```python
import requests

url = "http://127.0.0.1:8000/transcribe"
with open("audio.mp3", "rb") as f:
    files = {"file": f}
    response = requests.post(url, files=files)
    
print(response.json())
```

### Using Thunder Client (Recommended UI)
1. **URL**: `POST http://127.0.0.1:8000/transcribe`
2. **Body → Form**
3. **Add field**: Key=`file`, Type=`FILE`, select audio file
4. **Send**

See [THUNDER_CLIENT_FIX.md](THUNDER_CLIENT_FIX.md) for detailed setup.

## 🚀 Deployment

### Heroku
```bash
# Create Procfile
echo "web: gunicorn main:app --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:\$PORT --timeout 300" > Procfile

# Deploy
heroku login
heroku create your-app-name
git push heroku main
```

### Railway.app
```bash
# Connect GitHub repo and deploy
# Set PORT env var to 8000
```

### AWS EC2
```bash
# SSH into instance
ssh -i key.pem ubuntu@your-instance

# Install dependencies
sudo apt-get update
sudo apt-get install -y python3.11 python3.11-venv ffmpeg pkg-config

# Clone and setup
git clone <repo>
cd voice-to-text
python3.11 -m venv .venv
source .venv/bin/activate
pip install -e ".[server]"

# Run with systemd service
sudo cp voice-to-text.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable voice-to-text
sudo systemctl start voice-to-text
```

### Docker
```dockerfile
FROM python:3.11-slim

RUN apt-get update && apt-get install -y ffmpeg pkg-config && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY . .
RUN pip install --no-cache-dir ".[server]"

CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t voice-to-text .
docker run -p 8000:8000 voice-to-text
```

## 🐛 Troubleshooting

### Issue: "Port 8000 already in use"
```bash
# Kill process using port 8000
lsof -i :8000 | grep -v COMMAND | awk '{print $2}' | xargs kill -9
```

### Issue: "ffmpeg not found"
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt-get install ffmpeg

# CentOS/RHEL
sudo yum install ffmpeg
```

### Issue: "Permission denied: HuggingFace cache"
```bash
# Fix permissions
chmod -R u+w ~/.cache/huggingface
sudo chown -R $USER:$USER ~/.cache
```

### Issue: "ModuleNotFoundError" when running
```bash
# Ensure venv is activated
source .venv/bin/activate

# Reinstall requirements
pip install -e ".[server]"
```

### Issue: Slow transcription / High memory usage
```bash
# Use smaller model
WHISPER_MODEL=tiny python -m uvicorn main:app --port 8000

# Or reduce workers in production
gunicorn main:app --workers 2 --worker-class uvicorn.workers.UvicornWorker
```

## 📦 Requirements

See [pyproject.toml](pyproject.toml) for all dependencies:

- **faster-whisper** - Optimized Whisper transcription (core, always installed)
- **fastapi** - Web framework (`[server]` extra)
- **uvicorn** - ASGI server (`[server]` extra)
- **python-multipart** - Form parsing (`[server]` extra)

## 📄 License

MIT License - See LICENSE file

## 📞 Support

For issues or questions:
1. Check [Troubleshooting](#-troubleshooting) section
2. Review [THUNDER_CLIENT_FIX.md](THUNDER_CLIENT_FIX.md) for form upload issues
3. Check server logs: `tail -f server.log`

## 🔄 Project Status

✅ **Production Ready** - Fully tested and deployed

---

**Last Updated**: February 2, 2026
