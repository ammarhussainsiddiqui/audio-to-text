#!/usr/bin/env python3
"""Test script for transcription endpoint."""

import requests
import sys
from pathlib import Path

# Create test audio if it doesn't exist
test_audio = Path("/tmp/test_audio.wav")
if not test_audio.exists():
    import wave
    import struct
    import math
    
    freq = 440
    sample_rate = 16000
    duration = 3
    amplitude = 32767 // 2
    
    with wave.open(str(test_audio), 'w') as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(sample_rate)
        for i in range(int(duration * sample_rate)):
            sample = int(amplitude * math.sin(2 * math.pi * freq * i / sample_rate))
            wav.writeframes(struct.pack('<h', sample))
    print(f"✓ Created test audio: {test_audio}")

# Test the endpoint
url = "http://127.0.0.1:8000/transcribe"
files = {'file': open(test_audio, 'rb')}

print(f"\n📤 Sending file to {url}")
print(f"   File: {test_audio}")

try:
    response = requests.post(url, files=files)
    files['file'].close()
    
    print(f"\n📥 Response (Status {response.status_code}):")
    print(response.json())
    
except requests.exceptions.ConnectionError:
    print("❌ Error: Cannot connect to server on http://127.0.0.1:8000")
    print("   Make sure the server is running:")
    print("   audio-to-text-server   (or: python -m audio_to_text)")
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
