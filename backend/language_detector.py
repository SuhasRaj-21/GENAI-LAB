from langdetect import DetectorFactory, LangDetectException, detect_langs

DetectorFactory.seed = 42

LANGUAGES = {
    "en": "English", "kn": "Kannada", "hi": "Hindi", "ta": "Tamil",
    "te": "Telugu", "ml": "Malayalam", "bn": "Bengali", "mr": "Marathi",
    "gu": "Gujarati", "pa": "Punjabi", "or": "Odia", "as": "Assamese",
}

INDIC_SCRIPT_HINTS = {
    "ಅ": "kn", "ಹ": "kn", "ह": "hi", "अ": "hi", "க்": "ta", "க": "ta",
    "అ": "te", "ఆ": "te", "ക": "ml", "മ": "ml", "ব": "bn", "গ": "bn",
    "म": "mr", "અ": "gu", "ਪ": "pa", "ଓ": "or", "অ": "as",
}

def detect_language(text: str):
    text = (text or "").strip()
    if not text:
        return {"code": "en", "name": "English", "confidence": 0.0, "status": "uncertain"}
    for character, code in INDIC_SCRIPT_HINTS.items():
        if character in text:
            return {"code": code, "name": LANGUAGES[code], "confidence": 1.0, "status": "detected"}
    try:
        candidates = detect_langs(text)
        best = candidates[0]
        code = best.lang if best.lang in LANGUAGES else "en"
        name = LANGUAGES.get(code, "English")
        status = "detected" if len(text) > 20 and best.prob >= 0.75 else "uncertain"
        return {"code": code, "name": name, "confidence": round(best.prob, 3), "status": status}
    except LangDetectException:
        return {"code": "en", "name": "English", "confidence": 0.0, "status": "uncertain"}
