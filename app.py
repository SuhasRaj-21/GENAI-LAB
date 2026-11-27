import uuid
from flask import Flask, jsonify, render_template, request, session
from config import BASE_DIR, GEMINI_API_KEY, GEMINI_MODEL
from backend.gemini_service import GeminiService, GeminiError
from backend.language_detector import detect_language, LANGUAGES
from backend.conversation import ConversationStore
from backend.translation import translate_text
from backend.summarizer import summarize_text, simplify_text
from backend.voice_service import voice_status, wav_has_audio_signal
from backend.evaluation import sample_distribution
from datasets.dataset_manager import DatasetManager
from datasets import indic_talk, samanantar, flores, in22_conv, indic_voices
from utils.helpers import masked_key

app = Flask(__name__, template_folder=str(BASE_DIR / "templates"), static_folder=str(BASE_DIR / "static"))
app.secret_key = __import__("config").FLASK_SECRET_KEY
app.config["MAX_CONTENT_LENGTH"] = 9 * 1024 * 1024

gemini = GeminiService()
conversations = ConversationStore()
dataset_manager = DatasetManager()
DATASETS = [indic_talk.DATASET, samanantar.DATASET, flores.DATASET, in22_conv.DATASET, indic_voices.DATASET]
LOADERS = {
    "indic_talk": indic_talk.load_streaming,
    "samanantar": samanantar.load_streaming,
    "flores": flores.load_streaming,
    "in22_conv": in22_conv.load_streaming,
    "indic_voices": indic_voices.load_streaming,
}

def session_id():
    if "sid" not in session:
        session["sid"] = str(uuid.uuid4())
    return session["sid"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/translation")
def translation_page():
    return render_template("translation.html")

@app.route("/summarization")
def summarization_page():
    return render_template("summarization.html")

@app.route("/explanation")
def explanation_page():
    return render_template("explanation.html")

@app.route("/settings")
def settings_page():
    return render_template("settings.html")

@app.route("/api/status")
def status():
    return jsonify({
        "gemini_configured": gemini.configured,
        "api_key": masked_key(GEMINI_API_KEY),
        "model": GEMINI_MODEL,
        "voice": voice_status(),
    })

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    text = (data.get("message") or "").strip()
    if not text:
        return jsonify({"error": "Please enter a message."}), 400
    selected = data.get("language")
    detected = detect_language(text)
    language = selected if selected not in (None, "", "auto") else detected
    if isinstance(language, dict):
        language_code, language_name = language["code"], language["name"]
    else:
        language_code, language_name = language, language
    sid = session_id()
    prompt = (
        f"You are a helpful multilingual AI assistant. Reply primarily in {language_name}. "
        "Understand Romanized Indian languages and code-mixed queries. "
        "Keep the answer accurate, contextual, and concise unless the user asks for detail.\n\n"
        f"User message: {text}"
    )
    try:
        answer = gemini.generate(prompt, conversations.history(sid))
    except GeminiError as exc:
        return jsonify({"error": str(exc)}), 503
    conversations.add(sid, "user", text)
    conversations.add(sid, "assistant", answer)
    return jsonify({
        "response": answer,
        "detected": detected,
        "language": {"code": language_code, "name": language_name},
    })

@app.route("/api/transcribe", methods=["POST"])
def transcribe():
    audio_file = request.files.get("audio")
    if audio_file is None:
        return jsonify({"error": "No audio recording was received."}), 400
    mime_type = (audio_file.mimetype or "").lower()
    allowed_types = {
        "audio/webm", "audio/ogg", "audio/mp4", "audio/wav",
        "audio/mpeg", "audio/aac", "audio/flac",
    }
    if mime_type not in allowed_types:
        return jsonify({"error": "This browser's audio format is not supported."}), 415
    audio = audio_file.stream.read(8 * 1024 * 1024 + 1)
    if not audio:
        return jsonify({"error": "The audio recording is empty."}), 400
    if len(audio) > 8 * 1024 * 1024:
        return jsonify({"error": "Recording is too large. Keep voice recordings under 30 seconds."}), 413
    if mime_type == "audio/wav" and not wav_has_audio_signal(audio):
        return jsonify({"error": "No sound was detected. Check your microphone and try again."}), 422
    try:
        language_code = request.form.get("language", "auto")
        text = gemini.transcribe_audio(audio, mime_type, LANGUAGES.get(language_code, language_code))
    except GeminiError as exc:
        return jsonify({"error": str(exc)}), 503
    return jsonify({"transcript": text})

@app.route("/api/chat/history")
def chat_history():
    return jsonify({"messages": conversations.history(session_id())})

@app.route("/api/chat/clear", methods=["POST"])
def clear_chat():
    conversations.clear(session_id())
    return jsonify({"cleared": True})

@app.route("/api/translate", methods=["POST"])
def translate():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"error": "Please enter text to translate."}), 400
    try:
        return jsonify({"translation": translate_text(gemini, text, data.get("source", "auto"), data.get("target", "hi"))})
    except GeminiError as exc:
        return jsonify({"error": str(exc)}), 503

@app.route("/api/summarize", methods=["POST"])
def summarize():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"error": "Please enter text to summarize."}), 400
    language = data.get("language", "English")
    try:
        return jsonify({"result": summarize_text(gemini, text, data.get("detail", "short"), language)})
    except GeminiError as exc:
        return jsonify({"error": str(exc)}), 503

@app.route("/api/explain", methods=["POST"])
def explain():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    if not text:
        return jsonify({"error": "Please enter a concept or paragraph."}), 400
    try:
        return jsonify({"result": simplify_text(gemini, text, data.get("language", "English"), data.get("style", "simple"))})
    except GeminiError as exc:
        return jsonify({"error": str(exc)}), 503

@app.route("/api/datasets")
def dataset_status():
    cards = []
    rows_by_dataset = {}
    for item in DATASETS:
        meta = dataset_manager.metadata(item["id"])
        samples = dataset_manager.load_samples(item["id"])
        rows_by_dataset[item["name"]] = samples
        cards.append({**item, **meta})
    return jsonify({
        "datasets": cards,
        "distribution": sample_distribution(rows_by_dataset),
        "evaluations": {item["name"]: {"status": "Pending", "accuracy": None} for item in DATASETS},
    })

@app.route("/api/datasets/<dataset_id>/download", methods=["POST"])
def download_dataset(dataset_id):
    loader = LOADERS.get(dataset_id)
    if not loader:
        return jsonify({"error": "Unknown dataset."}), 404
    count, error = loader(dataset_manager)
    if error:
        return jsonify({"status": "unavailable", "error": error, "count": count}), 502
    return jsonify({"status": "downloaded", "count": count})

@app.route("/api/datasets/<dataset_id>/samples")
def dataset_samples(dataset_id):
    if dataset_id not in LOADERS:
        return jsonify({"error": "Unknown dataset."}), 404
    return jsonify({"samples": dataset_manager.load_samples(dataset_id)[:20]})

@app.route("/api/datasets/<dataset_id>/evaluate", methods=["POST"])
def evaluate_dataset(dataset_id):
    if dataset_id not in LOADERS:
        return jsonify({"error": "Unknown dataset."}), 404
    rows = dataset_manager.load_samples(dataset_id)
    if not rows:
        return jsonify({"status": "Pending", "error": "Download samples before evaluation.", "accuracy": None}), 409
    return jsonify({
        "status": "Completed - infrastructure check",
        "tested": len(rows),
        "accuracy": None,
        "note": "No labels were available, so no accuracy score was inferred.",
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
