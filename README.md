# Vaani AI - Multilingual Conversational Assistant

Vaani AI is a local, full-stack multilingual assistant for English and major Indian languages. It provides context-aware Gemini conversations, translation, summarization, simplified explanations, browser voice interaction, and a transparent dataset dashboard.

## Features

- Multilingual and code-mixed chat with short-text and Indic-script language detection
- Session-based multi-turn conversation context
- English and Indian-language translation
- Short and detailed summaries
- Beginner, simple, step-by-step, and detailed explanations
- Browser speech recognition with Gemini transcription fallback when the browser speech service is unavailable
- IndicTalk, Samanantar, FLORES-200, IN22-Conv, and IndicVoices metadata
- Streaming or selected-sample dataset downloads
- Dark and light themes
- Responsive premium SaaS interface

## Technology

Python, Flask, Google Gen AI SDK, python-dotenv, Hugging Face Datasets, Pandas, NumPy, LangDetect, HTML, CSS, JavaScript, Bootstrap 5, Lucide, and Chart.js.

## Project Structure

See the project folder. Main backend services are in `backend/`, dataset integrations are in `datasets/`, templates are in `templates/`, and static assets are in `static/`.

## Setup on Windows

1. Install Python 3.11 or newer and enable "Add Python to PATH".
2. Run `setup.bat`.
3. Open `.env` and set `GEMINI_API_KEY`.
4. Optionally change `GEMINI_MODEL`.
5. Run `run.bat`.
6. Open `http://127.0.0.1:5000`.

The `.env.example` file contains the supported configuration keys. Never commit the real `.env` file.

## Gemini Configuration

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-3-flash-preview
```

The app remains usable without a key: Gemini-dependent endpoints return a clear configuration message rather than crashing.

## Dataset Methodology

Downloads use streaming and a configurable sample limit (`DATASET_SAMPLE_LIMIT`, default 25). The dashboard shows real local loaded counts and download status. Dataset cards do not invent evaluation metrics. An evaluation can only report completed accuracy when genuine labeled records and a clearly defined metric are available.

- IndicTalk: https://huggingface.co/datasets/LingoIITGN/IndicTalk
- Samanantar: https://huggingface.co/datasets/ai4bharat/samanantar
- FLORES-200: https://github.com/facebookresearch/flores
- IN22-Conv: https://huggingface.co/datasets/ai4bharat/IN22-Conv
- IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices

Gated, unavailable, or network-dependent datasets are handled gracefully.

## Testing

Run the Flask test suite from the project folder:

```bat
.venv\Scripts\python -m unittest tests.test_app
```

## IEEE Research Paper

The project paper is provided in `research_paper.tex` using the IEEE conference `IEEEtran` class. Replace the author and institution placeholders before submission. Compile it with a LaTeX installation that includes `IEEEtran` and `TikZ`, for example:

```bat
pdflatex research_paper.tex
```

The paper cites its dataset and model sources and distinguishes software tests from unmeasured multilingual quality results. No similarity percentage is claimed; review and cite sources according to your institution's requirements.

## Limitations

- Voice recognition quality depends on browser support.
- Dataset availability and schema depend on Hugging Face access and authentication.
- Romanized-language detection is probabilistic.
- Gemini output and model availability depend on the configured API key and model.

## Future Enhancements

- Persistent conversation storage
- User accounts
- Audio dataset transcription evaluation
- Automatic dataset schema detection
- Additional downloadable language pairs
