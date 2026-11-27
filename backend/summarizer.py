def summarize_text(gemini, text, detail, language):
    length = "a concise summary" if detail == "short" else "a detailed but readable summary"
    prompt = (
        f"Produce {length} of the text below. Write the result in {language}. "
        "Preserve important facts and avoid adding unsupported information.\n\n" + text
    )
    return gemini.generate(prompt, temperature=0.3)

def simplify_text(gemini, text, language, style):
    style_instructions = {
        "beginner": "Explain it for a beginner using simple words.",
        "simple": "Use clear, easy-to-understand language.",
        "steps": "Explain it in a numbered step-by-step format.",
        "detailed": "Give a simple overview, explain key terms, and add examples.",
    }
    prompt = (
        f"{style_instructions.get(style, style_instructions['simple'])} "
        f"Answer in {language}. Explain the following clearly:\n\n{text}"
    )
    return gemini.generate(prompt, temperature=0.4)
