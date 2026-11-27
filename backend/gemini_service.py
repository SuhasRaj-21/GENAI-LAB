from google import genai
from google.genai import types
from config import GEMINI_API_KEY, GEMINI_MODEL

class GeminiError(Exception):
    pass

def friendly_gemini_error(exc):
    message = str(exc).lower()
    if "api key" in message or "401" in message or "403" in message:
        return GeminiError("The Gemini API key is invalid or unauthorized.")
    if "429" in message or "quota" in message:
        return GeminiError("Gemini rate limit or quota reached. Please try again later.")
    if "503" in message or "high demand" in message or "unavailable" in message:
        return GeminiError("Gemini is temporarily unavailable due to high demand. Please try again shortly.")
    if "network" in message or "connection" in message or "timeout" in message:
        return GeminiError("Could not reach Gemini. Check your internet connection.")
    return GeminiError(f"Gemini request failed: {exc}")

class GeminiService:
    def __init__(self, api_key=None, model=None):
        self.api_key = api_key if api_key is not None else GEMINI_API_KEY
        self.model = model or GEMINI_MODEL
        self.client = genai.Client(api_key=self.api_key) if self.api_key else None

    @property
    def configured(self):
        return bool(self.api_key)

    def generate(self, prompt, history=None, temperature=0.7):
        if not self.configured:
            raise GeminiError("Gemini API key is missing. Add GEMINI_API_KEY to the local .env file.")
        try:
            contents = []
            for item in history or []:
                role = "user" if item["role"] == "user" else "model"
                contents.append(types.Content(role=role, parts=[types.Part(text=item["content"])]))
            contents.append(types.Content(role="user", parts=[types.Part(text=prompt)]))
            response = self.client.models.generate_content(
                model=self.model,
                contents=contents,
                config=types.GenerateContentConfig(temperature=temperature),
            )
            if not response.text:
                raise GeminiError("Gemini returned an empty response.")
            return response.text.strip()
        except GeminiError:
            raise
        except Exception as exc:
            raise friendly_gemini_error(exc) from exc

    def transcribe_audio(self, audio, mime_type, language="auto"):
        if not self.configured:
            raise GeminiError("Gemini API key is missing. Add GEMINI_API_KEY to the local .env file.")
        prompt = (
            "Transcribe only speech that is clearly audible in the attached recording. "
            "Preserve the spoken words and writing system. If the speaker code-switches, "
            "retain the language changes. Do not invent, complete, or infer missing speech. "
            "If there is no audible speech, return exactly [NO_SPEECH]. "
            "Return only the transcription without commentary."
        )
        if language and language != "auto":
            prompt += f" The expected spoken language is {language}."
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=[
                    types.Content(
                        role="user",
                        parts=[
                            types.Part(text=prompt),
                            types.Part.from_bytes(data=audio, mime_type=mime_type),
                        ],
                    )
                ],
                config=types.GenerateContentConfig(temperature=0),
            )
            if not response.text:
                raise GeminiError("No speech could be transcribed. Try speaking more clearly.")
            transcript = response.text.strip()
            if transcript.upper() == "[NO_SPEECH]":
                raise GeminiError("No speech was detected. Check your microphone and try again.")
            return transcript
        except GeminiError:
            raise
        except Exception as exc:
            raise friendly_gemini_error(exc) from exc
