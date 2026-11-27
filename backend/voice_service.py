"""Browser-native voice is implemented in static/js/voice.js."""

import io
import wave
import numpy as np

def voice_status():
    return {
        "speech_recognition": "browser-native",
        "text_to_speech": "browser-native",
        "transcription_fallback": "Gemini multimodal API",
        "local_model_required": False,
    }

def wav_has_audio_signal(audio):
    try:
        with wave.open(io.BytesIO(audio), "rb") as wav_file:
            sample_width = wav_file.getsampwidth()
            frames = wav_file.readframes(wav_file.getnframes())
    except (wave.Error, EOFError):
        return True
    if not frames:
        return False
    if sample_width == 1:
        samples = np.frombuffer(frames, dtype=np.uint8).astype(np.int16) - 128
    elif sample_width == 2:
        samples = np.frombuffer(frames, dtype="<i2")
    elif sample_width == 3:
        packed = np.frombuffer(frames, dtype=np.uint8)
        if len(packed) % 3:
            return True
        packed = packed.reshape(-1, 3).astype(np.int32)
        samples = packed[:, 0] | (packed[:, 1] << 8) | (packed[:, 2] << 16)
        samples = (samples ^ 0x800000) - 0x800000
    elif sample_width == 4:
        samples = np.frombuffer(frames, dtype="<i4")
    else:
        return True
    if samples.size == 0:
        return False
    rms = np.sqrt(np.mean(samples.astype(np.float64) ** 2))
    threshold = max(1.0, float(1 << (sample_width * 8 - 1)) * 0.008)
    return rms > threshold
