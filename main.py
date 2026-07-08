from fastapi import FastAPI, UploadFile, File, HTTPException
from faster_whisper import WhisperModel
import tempfile
import os
import shutil
import subprocess

# Set HuggingFace cache to a writable location
os.environ["HF_HOME"] = os.path.expanduser("~/Library/Caches/huggingface")

app = FastAPI()

# Configure model via environment (optional)
MODEL_SIZE = os.getenv("WHISPER_MODEL", "base")
COMPUTE_TYPE = os.getenv("WHISPER_COMPUTE_TYPE", "int8")

# Lazy load model on first request (avoids HuggingFace cache issues at startup)
_model = None

def get_model():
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


@app.get("/")
def read_root():
    return {"status": "ok", "service": "audio-transcribe"}


@app.post("/debug")
async def debug_form(file: UploadFile = File(None)):
    """Debug endpoint to check form data being sent."""
    if file is None:
        return {"error": "No file received", "hint": "Make sure type is FILE, not TEXT"}
    
    content = await file.read()
    return {
        "status": "received",
        "filename": file.filename,
        "content_type": file.content_type,
        "size_bytes": len(content),
        "hint": "File received correctly! Try /transcribe now"
    }


@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    if not file:
        raise HTTPException(status_code=400, detail="No file uploaded")

    suffix = os.path.splitext(file.filename)[1] or ""

    # Save uploaded bytes to a temporary file
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    wav_path = tmp_path + ".wav"

    try:
        # If ffmpeg is available, convert to 16k mono WAV for best compatibility
        if shutil.which("ffmpeg"):
            try:
                _ffmpeg_convert(tmp_path, wav_path)
                audio_for_model = wav_path
            except subprocess.CalledProcessError:
                raise HTTPException(status_code=500, detail="ffmpeg failed to convert the file")
        else:
            # No ffmpeg: pass the original file to the model (may work for some formats)
            audio_for_model = tmp_path

        model = get_model()
        segments, info = model.transcribe(audio_for_model)

        text = " ".join(segment.text for segment in segments).strip()

        return {"filename": file.filename, "language": info.language, "text": text}

    finally:
        # cleanup temp files
        for p in (tmp_path, wav_path):
            try:
                if p and os.path.exists(p):
                    os.remove(p)
            except Exception:
                pass
