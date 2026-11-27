from backend.gemini_service import GeminiError

LANGUAGE_NAMES = {
    "en": "English", "kn": "Kannada", "hi": "Hindi", "ta": "Tamil",
    "te": "Telugu", "ml": "Malayalam", "bn": "Bengali", "mr": "Marathi",
    "gu": "Gujarati", "pa": "Punjabi", "or": "Odia", "as": "Assamese",
}

def translate_text(gemini, text, source, target):
    source_name = LANGUAGE_NAMES.get(source, source)
    target_name = LANGUAGE_NAMES.get(target, target)
    prompt = (
        f"Translate the following text accurately from {source_name} to {target_name}. "
        "Preserve meaning, tone, names, numbers, and code-mixed expressions. "
        "Return only the translated text.\n\n" + text
    )
    return gemini.generate(prompt, temperature=0.2)
