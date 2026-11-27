import unittest
from io import BytesIO
import wave
from unittest.mock import patch
from app import app

class AppTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_pages_load(self):
        for route in ("/", "/dashboard", "/translation", "/summarization", "/explanation", "/settings"):
            response = self.client.get(route)
            self.assertEqual(response.status_code, 200)

    def test_homepage_contains_landing_sections_and_chat_entry(self):
        response = self.client.get("/")
        self.assertIn(b"Big ideas.", response.data)
        self.assertIn(b"id=\"features\"", response.data)
        self.assertIn(b"id=\"how-it-works\"", response.data)
        self.assertIn(b"data-start-chat", response.data)

    def test_status(self):
        response = self.client.get("/api/status")
        self.assertEqual(response.status_code, 200)
        data = response.get_json()
        self.assertIn("gemini_configured", data)

    def test_chat_requires_text(self):
        response = self.client.post("/api/chat", json={"message": ""})
        self.assertEqual(response.status_code, 400)

    def test_translation_requires_text(self):
        response = self.client.post("/api/translate", json={"text": ""})
        self.assertEqual(response.status_code, 400)

    def test_transcription_requires_audio(self):
        response = self.client.post("/api/transcribe", data={})
        self.assertEqual(response.status_code, 400)

    def test_transcription_rejects_unsupported_audio_format(self):
        response = self.client.post(
            "/api/transcribe",
            data={"audio": (BytesIO(b"not audio"), "voice.txt", "text/plain")},
        )
        self.assertEqual(response.status_code, 415)

    def test_transcription_rejects_silent_wav(self):
        silent_audio = BytesIO()
        with wave.open(silent_audio, "wb") as recording:
            recording.setnchannels(1)
            recording.setsampwidth(2)
            recording.setframerate(16000)
            recording.writeframes(b"\x00\x00" * 1600)
        with patch("app.gemini.transcribe_audio") as transcribe_audio:
            response = self.client.post(
                "/api/transcribe",
                data={"audio": (BytesIO(silent_audio.getvalue()), "silence.wav", "audio/wav")},
            )
        self.assertEqual(response.status_code, 422)
        transcribe_audio.assert_not_called()

    def test_transcription_uses_gemini_for_supported_audio(self):
        with patch("app.gemini.transcribe_audio", return_value="ನಮಸ್ಕಾರ") as transcribe_audio:
            response = self.client.post(
                "/api/transcribe",
                data={
                    "audio": (BytesIO(b"sample audio"), "voice.webm", "audio/webm"),
                    "language": "kn",
                },
            )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {"transcript": "ನಮಸ್ಕಾರ"})
        transcribe_audio.assert_called_once_with(b"sample audio", "audio/webm", "Kannada")

    def test_dataset_status(self):
        response = self.client.get("/api/datasets")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.get_json()["datasets"]), 5)

    def test_missing_api_key_message(self):
        response = self.client.post("/api/chat", json={"message": "Hello"})
        self.assertIn(response.status_code, (200, 503))

if __name__ == "__main__":
    unittest.main()
