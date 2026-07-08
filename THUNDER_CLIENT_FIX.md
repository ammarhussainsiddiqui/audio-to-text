# Thunder Client Form Upload - Complete Guide

## ❌ Error: "Field required"

This happens when the `file` form field isn't being sent correctly.

---

## ✅ CORRECT Thunder Client Setup

### Step 1: URL & Method
```
POST http://127.0.0.1:8000/transcribe
```

### Step 2: Body Tab Setup
1. Click **Body** tab
2. Select **Form** from the dropdown (NOT "Form Data", NOT "Raw")
3. Do NOT set Content-Type manually - Thunder Client will do it

### Step 3: Add Form Field
**IMPORTANT**: Follow exactly:

| Setting | Value |
|---------|-------|
| **Key** | `file` (lowercase, exact) |
| **Type** | **FILE** (from dropdown) |
| **Value** | Click file icon → select your audio file |

✅ **CORRECT**:
```
file    [FILE]    /Users/ammarsiddiqui/Desktop/WhatsApp Ppt 2026-02-02 at 6.10.03 PM.ogg
```

❌ **WRONG**:
```
file    [TEXT]    /path/to/file.ogg     ← Type must be FILE
```

---

## 🔍 Debug: Check What Thunder Client Sends

If still getting "Field required", try this alternative:

### Option A: Use curl (guaranteed to work)
```bash
curl -X POST "http://127.0.0.1:8000/transcribe" \
  -F "file=@/Users/ammarsiddiqui/Desktop/WhatsApp Ppt 2026-02-02 at 6.10.03 PM.ogg"
```

### Option B: Use Thunder Client Variables
1. Create a variable for file path:
   - Name: `audioFile`
   - Value: `/Users/ammarsiddiqui/Desktop/WhatsApp Ppt 2026-02-02 at 6.10.03 PM.ogg`

2. In form field:
   - Key: `file`
   - Type: `FILE`
   - Value: `{{audioFile}}`

---

## 🎯 Step-by-Step Screenshots Reference

1. **Top**: URL bar = `POST http://127.0.0.1:8000/transcribe`
2. **Left panel**: Click **Body**
3. **Dropdown**: Select **Form** (purple icon)
4. **Form table**: 
   - Left column (Key): type `file`
   - Middle column (Type): select **FILE** (dropdown)
   - Right column (Value): click 📁 icon, select audio file
5. **Send button**: Click to send

---

## ✅ Expected Success Response

```json
{
  "filename": "WhatsApp Ppt 2026-02-02 at 6.10.03 PM.ogg",
  "language": "en",
  "text": "your transcribed audio text here..."
}
```

---

## 🆘 Still Not Working?

Try curl command to test server:
```bash
curl -X POST "http://127.0.0.1:8000/transcribe" \
  -F "file=@/Users/ammarsiddiqui/Desktop/WhatsApp Ppt 2026-02-02 at 6.10.03 PM.ogg"
```

If curl works but Thunder Client doesn't:
- Clear Thunder Client cache
- Restart Thunder Client
- Check file path has no special characters
