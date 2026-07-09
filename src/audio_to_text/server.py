import os
import subprocess

from fastapi import FastAPI, File, HTTPException, UploadFile

from . import core

app = FastAPI()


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
        "hint": "File received correctly! Try /transcribe now",
    }


@app.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    if not file:
        raise HTTPException(status_code=400, detail="No file uploaded")

    suffix = os.path.splitext(file.filename)[1] or ""
    data = await file.read()

    try:
        result = core.transcribe_bytes(data, suffix=suffix)
    except subprocess.CalledProcessError:
        raise HTTPException(status_code=500, detail="ffmpeg failed to convert the file")

    return {"filename": file.filename, **result}
