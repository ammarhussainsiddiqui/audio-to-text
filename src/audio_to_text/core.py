import os
import shutil
import subprocess
import tempfile

from faster_whisper import WhisperModel

# Set HuggingFace cache to a writable location
os.environ.setdefault("HF_HOME", os.path.expanduser("~/Library/Caches/huggingface"))

# Configure model via environment (optional)
MODEL_SIZE = os.getenv("WHISPER_MODEL", "base")
COMPUTE_TYPE = os.getenv("WHISPER_COMPUTE_TYPE", "int8")

# Lazy load model on first use (avoids HuggingFace cache issues at startup)
_model = None


def get_model() -> WhisperModel:
    global _model
    if _model is None:
        _model = WhisperModel(MODEL_SIZE, compute_type=COMPUTE_TYPE)
    return _model


def _ffmpeg_convert(input_path: str, output_path: str) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        input_path,
        "-ar",
        "16000",
        "-ac",
        "1",
        output_path,
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def transcribe_file(path: str) -> dict:
    """Transcribe an audio file already on disk. Returns {"language": str, "text": str}."""
    wav_path = path + ".converted.wav"
    audio_for_model = path

    try:
        if shutil.which("ffmpeg"):
            _ffmpeg_convert(path, wav_path)
            audio_for_model = wav_path

        model = get_model()
        segments, info = model.transcribe(audio_for_model)
        text = " ".join(segment.text for segment in segments).strip()

        return {"language": info.language, "text": text}
    finally:
        if audio_for_model == wav_path and os.path.exists(wav_path):
            os.remove(wav_path)


def transcribe_bytes(data: bytes, suffix: str = "") -> dict:
    """Transcribe raw audio bytes. Writes to a temp file, transcribes, and cleans up."""
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp.write(data)
        tmp_path = tmp.name

    try:
        return transcribe_file(tmp_path)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
