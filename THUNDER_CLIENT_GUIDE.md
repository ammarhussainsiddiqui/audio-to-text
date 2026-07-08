# Thunder Client Setup Guide

## ✅ Correct Form Data Setup

### Step 1: Create Request
- **Method**: `POST`
- **URL**: `http://127.0.0.1:8000/transcribe`

### Step 2: Set Body to Form
1. Click **Body** tab
2. Select **Form** from dropdown (NOT Form Data)
3. Set **Content-Type** to `application/x-www-form-urlencoded` or `multipart/form-data`

### Step 3: Add Form Field
1. **Field Name**: `file` (exactly this)
2. **Type**: Select **FILE** (not TEXT)
3. **Value**: Click the file picker and select your audio file
   - Example: `/Users/ammarsiddiqui/Desktop/WhatsApp Ppt 2026-02-02 at 6.10.03 PM.ogg`

### Step 4: Send Request
Click **Send**

---

## 📝 Example Form Body

```
Key: file
Type: FILE
Value: /Users/ammarsiddiqui/Desktop/WhatsApp Ppt 2026-02-02 at 6.10.03 PM.ogg
```

---

## ✅ Expected Response

```json
{
  "filename": "WhatsApp Ppt 2026-02-02 at 6.10.03 PM.ogg",
  "language": "en",
  "text": "Transcribed audio content here..."
}
```

---

## 🐛 Common Issues

### Issue: "Field required" Error
**Cause**: File type not selected correctly
**Fix**: Make sure field type is **FILE**, not TEXT

### Issue: File path not found
**Cause**: Wrong path
**Fix**: Use the full path starting with `/Users/`

### Issue: 500 Error
**Cause**: ffmpeg conversion failed
**Fix**: Ensure ffmpeg is installed: `brew install ffmpeg`

---

## Alternative: Use curl

```bash
curl -X POST "http://127.0.0.1:8000/transcribe" \
  -F "file=@/Users/ammarsiddiqui/Desktop/WhatsApp Ppt 2026-02-02 at 6.10.03 PM.ogg"
```

---

## Start/Stop Server

**Start**:
```bash
cd /Users/ammarsiddiqui/Desktop/TurnUpTechnologies/voice-to-text
eval "$(pyenv init -)"
source .venv/bin/activate
python -m uvicorn main:app --port 8000
```

**Stop**: Press `CTRL+C`
