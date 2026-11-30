# Vaani AI

### Design of a Context-Aware Multilingual Assistant for Indian Languages

Vaani AI is a locally hosted, Flask-based multilingual assistant
prototype designed to make conversational AI and common language-support
tasks more accessible to users who communicate in English, Indian
languages, native scripts, Romanized text, or code-mixed language.

The application uses Google's Gemini generative model through the
official Google Gen AI Python SDK. It provides multilingual chat,
bounded conversational context, language identification, translation,
summarization, simplified explanations, and optional speech input. It
also includes streaming-oriented adapters for five Indian-language
dataset resources that can be inspected and used in a future evaluation
workflow.

> **Project status:** Vaani AI is a software prototype and evaluation
> framework, not a trained or benchmarked multilingual model. The
> research paper reports 11 passing local unit tests, six tested
> application routes, and zero cached samples for each of the five
> datasets at the time of paper preparation. Translation,
> language-identification, summarization, and speech-quality benchmark
> scores were not measured. Do not interpret the prototype as having
> verified language accuracy.

------------------------------------------------------------------------

## Table of Contents

-   [1. Project Overview](#1-project-overview)
-   [2. Problem Statement](#2-problem-statement)
-   [3. Objectives](#3-objectives)
-   [4. Key Features](#4-key-features)
-   [5. Supported Languages](#5-supported-languages)
-   [6. System Architecture](#6-system-architecture)
-   [7. Technology Stack](#7-technology-stack)
-   [8. Research Datasets](#8-research-datasets)
-   [9. Application Workflow](#9-application-workflow)
-   [10. Requirements](#10-requirements)
-   [11. Installation and Setup](#11-installation-and-setup)
-   [12. Environment Configuration](#12-environment-configuration)
-   [13. Running the Application](#13-running-the-application)
-   [14. Using the Application](#14-using-the-application)
-   [15. Dataset Streaming and Local
    Cache](#15-dataset-streaming-and-local-cache)
-   [16. Speech Input Workflow](#16-speech-input-workflow)
-   [17. Conversation Context
    Management](#17-conversation-context-management)
-   [18. API and Backend Design](#18-api-and-backend-design)
-   [19. Testing and Validation](#19-testing-and-validation)
-   [20. Evaluation Methodology](#20-evaluation-methodology)
-   [21. Security and Privacy](#21-security-and-privacy)
-   [22. Known Limitations](#22-known-limitations)
-   [23. Troubleshooting](#23-troubleshooting)
-   [24. Future Enhancements](#24-future-enhancements)
-   [25. Research Contribution](#25-research-contribution)
-   [26. References](#26-references)
-   [27. Authors](#27-authors)
-   [28. Disclaimer](#28-disclaimer)

------------------------------------------------------------------------

## 1. Project Overview

Language diversity can make it difficult for people to use
conversational AI systems that primarily support formal English. In
everyday communication, users may switch between English and an Indian
language, write an Indian language using the Latin alphabet, or combine
multiple languages in one message.

Vaani AI addresses this interaction challenge through a lightweight
local web application. A browser-based interface communicates with a
Python Flask backend. The backend validates requests, identifies or
accepts the requested language, prepares task-specific prompts, and
calls the configured Gemini model when generation is required.

The application also provides a dataset manager that can stream a
bounded number of examples from selected Hugging Face dataset
repositories. These examples are intended for inspection and future
evaluation---not for training or fine-tuning Gemini.

### Project at a glance

| Item | Description |
| --- | --- |
| Project name | Vaani AI |
| Project type | Multilingual generative-AI web application |
| Primary purpose | Indian-language conversational assistance |
| Backend | Python and Flask |
| Generative service | Google Gemini API |
| SDK | Google Gen AI Python SDK |
| Language detection | `langdetect` with selected Indic-script hints |
| Dataset access | Hugging Face Datasets streaming interface |
| Frontend | HTML, CSS and JavaScript |
| Speech input | Browser Web Speech API with audio-upload fallback |
| Local deployment | Python virtual environment |
| Docker | Not required by the research design |
| Local LLM | Not required |
| Conversation storage | Bounded, in-memory, session-scoped history |

------------------------------------------------------------------------

## 2. Problem Statement

Many conversational systems are optimized primarily for English and may
not adequately reflect how Indian-language users communicate. Users may:

-   Write in an Indian language using its native script.
-   Use Romanized spellings of Indian-language words.
-   Mix English technical terms with an Indian language.
-   Switch languages during a conversation.
-   Expect the assistant to retain the subject of a conversation across
    multiple turns.
-   Need translation, summarization, or simplified explanations in a
    selected language.
-   Prefer speaking rather than typing.

The project aims to provide one interface for these common interactions
while keeping the local application lightweight. It also establishes a
dataset-aware evaluation plan so that future language-quality testing
can be conducted using appropriate resources and metrics.

### Scope

The prototype includes multilingual text interaction, selected language
identification, task-specific prompt paths, optional audio
transcription, bounded conversational context, and dataset sample
management.

It does **not** claim to solve all Romanized or code-mixed
language-identification problems, guarantee factual correctness, provide
certified translations, or establish benchmark-level performance.

------------------------------------------------------------------------

## 3. Objectives

1.  Develop a lightweight web interface for multilingual interaction.
2.  Support chat in English and selected Indian languages.
3.  Preserve a limited number of recent conversation turns within a
    session.
4.  Provide translation, summarization, and simplified-explanation
    workflows.
5.  Offer language identification as a routing hint.
6.  Support optional speech input through browser-native speech
    recognition or an audio-upload fallback.
7.  Integrate streaming-oriented adapters for five relevant research
    datasets.
8.  Keep API credentials on the server side.
9.  Report dataset cache state and software checks transparently.
10. Define a reproducible evaluation plan for future language-quality
    studies.

------------------------------------------------------------------------

## 4. Research and Development Methodology

Vaani AI follows a prototype-oriented design and implementation methodology. The work is organized into sequential phases, beginning with the multilingual interaction problem and ending with software validation and a proposed language-quality evaluation plan.

### 4.1 Problem identification and scope definition

The first phase identifies the challenges faced by users who communicate through Indian languages, native scripts, Romanized text, and code-mixed sentences. The project scope is then defined around a lightweight local web application that supports multilingual chat, common text-processing tasks, optional speech input, and dataset-oriented evaluation.

The scope deliberately distinguishes application functionality from language-model performance. The project does not train or fine-tune a foundation model.

### 4.2 Literature review and dataset selection

The second phase reviews research resources that represent different dimensions of Indian-language technology:

- **IndicTalk** for multi-turn, persona-oriented, and code-mixed conversational examples.
- **Samanantar** for English–Indic parallel text.
- **FLORES-200** for controlled multilingual translation evaluation.
- **IN22-Conv** for conversational translation.
- **IndicVoices** for multilingual speech resources.

These datasets are selected as complementary resources for future inspection and evaluation. Their different licenses, access conditions, configurations, splits, and annotation structures must be respected. They are not used to train or fine-tune Gemini in this project.

### 4.3 System design

The application is designed with a browser-based presentation layer and a local Flask backend. The architecture separates the main responsibilities into the following components:

1. **Presentation layer:** HTML, CSS, and JavaScript provide the user interface.
2. **API layer:** Flask serves pages, validates requests, and routes task-specific operations.
3. **Language identification:** selected Indic-script checks and `langdetect` provide a language hint.
4. **Prompt construction:** task-specific instructions are prepared for chat, translation, summarization, and explanation.
5. **Generative service:** the backend calls Gemini through the Google Gen AI Python SDK.
6. **Conversation store:** recent role/content messages are maintained in bounded, session-scoped process memory.
7. **Dataset manager:** Hugging Face Datasets streaming is used to retrieve a bounded number of records.
8. **Local storage:** acquired samples and status metadata are saved as JSON files.

This separation keeps the local application lightweight while making external service dependencies explicit.

### 4.4 Implementation of multilingual interaction

The user submits text through the browser. Flask validates the request and obtains the selected response language or a language hint from the detector. The backend then builds a prompt using the task instructions, recent conversation context where applicable, and the current input.

For chat, the recent turns are converted into Gemini content roles and included with the current message. For translation, the prompt specifies source and target languages and requests preservation of meaning, tone, names, and numbers. For summarization, the prompt includes the requested summary length and destination language. For explanation, it includes the selected explanation style.

The generated response is returned to the browser. Successful chat exchanges are added to the in-memory conversation history. Prompt instructions guide generation but do not guarantee correctness or consistent language selection.

### 4.5 Implementation of speech input

The speech workflow first attempts browser-native speech recognition through the Web Speech API. If the browser reports a network or speech-service error, the interface can record audio using `MediaRecorder` and submit it to the Flask transcription endpoint.

The backend validates the media type and upload size before sending the audio to Gemini for transcription. The research paper specifies a client recording limit of 30 seconds and a server upload limit of 8 MiB. Speech synthesis remains browser-native.

### 4.6 Dataset adapter and sample-management process

Each dataset is represented by an adapter configured for its Hugging Face repository and available dataset configuration. The manager uses streaming to avoid downloading an entire corpus and limits the number of records saved locally.

The process is:

1. Select the dataset adapter.
2. Check its repository identifier, configuration, split, and access requirements.
3. Attempt to access the dataset through the Hugging Face Datasets interface.
4. Stream only the configured sample limit.
5. Save successfully acquired records and status metadata locally.
6. Display the local cache count and adapter status.

A failed or gated repository is reported as unavailable rather than being represented as a successful download. The cache count describes records stored by this application, not the total size of the source dataset.

### 4.7 Software testing and validation

The implementation is checked through local unit tests covering rendered pages, request-field validation, dataset-card count, transcription upload validation, WAV silence rejection, and a transcription route tested with a mocked Gemini response.

The paper reports eleven passing local unit tests and six tested application routes/pages. These checks validate selected software paths only. They do not measure translation quality, language-identification accuracy, summarization factuality, or speech-recognition performance.

### 4.8 Proposed language-quality evaluation

After dataset access and sample preparation, a controlled evaluation can be conducted separately for each task:

- **Language identification:** precision, recall, F1-score, macro-F1, and confusion matrix, with native-script, Romanized, short, and code-mixed inputs analyzed separately.
- **Translation:** sacreBLEU and chrF against valid references, supplemented by bilingual human judgments of adequacy and fluency.
- **Conversational translation:** turn-level meaning and dialogue consistency, while retaining conversation boundaries.
- **Speech transcription:** WER and CER, stratified by language and recording condition.
- **Summarization and simplification:** factuality and human comprehensibility assessments.

The evaluation should record dataset revision, configuration, split, language direction, sample count, model identifier, prompt version, decoding settings, API date, and failure count. Test examples should be held out from prompt development. Results should be reported per language and direction, with confidence intervals and sample counts where appropriate.

**Methodology status:** The research paper reports the software prototype and its unit-test observations. The dataset-based language-quality evaluation is a proposed next phase; it is not reported as completed.

---

## 4. Key Features

### 4.1 Multilingual chat

Users can submit a message and select a response language or use
automatic language detection. The backend combines multilingual
instructions, response-language instructions, code-mixing and
Romanization guidance, recent conversation turns, and the current
message into a prompt for Gemini.

Prompt instructions guide the model but do not guarantee that every
response will use the requested language or script consistently.

### 4.2 Language identification

The prototype combines selected Indic-script character checks with the
`langdetect` library. The detector returns:

-   A predicted language code.
-   A display label.
-   A confidence value, where available.
-   A status indicating whether the result meets the application's
    heuristic.

Language identification is intended as a routing hint, not proof of a
message's language. Short messages, names, Romanized text, and
code-mixed sentences can be ambiguous.

### 4.3 Translation

The translation workflow specifies the source and target languages and
prompts Gemini to preserve meaning, tone, names, and numbers. The prompt
requests only the translated text.

Generated translations should be reviewed where accuracy is important.
The research paper does not report translation benchmark scores.

### 4.4 Summarization

Users can request a short or detailed summary and select a destination
language. The model generates the summary based on the supplied text and
task instructions.

### 4.5 Simplified explanations

The explanation workflow supports styles such as:

-   Beginner-friendly.
-   Simple language.
-   Step-by-step.
-   Detailed explanation.

The chosen style is communicated through the task prompt; it is not a
separately trained model.

### 4.6 Speech input

The browser first attempts its native Speech Recognition interface. If
the browser reports a network or speech-service error, the application
can use microphone capture through `MediaRecorder` and upload the
recording to the Flask backend for Gemini transcription.

The paper describes a maximum recording duration of 30 seconds and a
server-side audio upload limit of 8 MiB. Speech synthesis remains
browser-native. The application does not retain audio as a persistent
user recording.

### 4.7 Dataset manager

The dataset manager uses the Hugging Face Datasets streaming interface
to retrieve bounded samples from five specified resources. It stores
successfully acquired samples and status metadata locally.

The paper describes a default sample limit of 25 in the current
configuration. The dashboard reports local cache counts and adapter
status---not the total size of the original datasets.

------------------------------------------------------------------------

## 5. Supported Languages

The application scope specifies English and the following twelve
Indian-language codes:

| Language | Common language name |
| --- | --- |
| Kannada | ಕನ್ನಡ |
| Hindi | हिन्दी |
| Tamil | தமிழ் |
| Telugu | తెలుగు |
| Malayalam | മലയാളം |
| Bengali | বাংলা |
| Marathi | मराठी |
| Gujarati | ગુજરાતી |
| Punjabi | ਪੰਜਾਬੀ |
| Odia | ଓଡ଼ିଆ |
| Assamese | অসমীয়া |
| English | English |

The presence of a language in the interface does not imply equal
accuracy across all languages, scripts, dialects, or input styles.
Romanized and code-mixed input remains a known challenge.

------------------------------------------------------------------------

## 6. System Architecture

Vaani AI follows a local-first application architecture with external
services for generation and dataset access.

### High-level architecture

``` text
+-------------------------------+
|          Browser UI           |
|      HTML, CSS, JavaScript    |
|                               |
| Chat | Translate | Summarize  |
| Explain | Datasets | Settings |
|        Speech Input           |
+---------------+---------------+
                |
                | HTTP / JSON
                | Multipart audio
                v
+-------------------------------+
|          Flask API            |
|                               |
| Request validation            |
| Routing and task handlers     |
| Session identification        |
+-------+------------+----------+
        |            |
        |            |
        v            v
+---------------+  +----------------------+
| Language      |  | Prompt / Task        |
| Detector      |  | Builder              |
|               |  | Chat, Translate,     |
| Script hints  |  | Summarize, Explain   |
| langdetect    |  +-----------+----------+
+---------------+              |
                               v
                    +----------------------+
                    | External Gemini API  |
                    | Text generation      |
                    | Audio transcription  |
                    +----------------------+

+-------------------------------+
|        Dataset Manager        |
|                               |
| Hugging Face streaming        |
| Bounded sample retrieval      |
| Status and metadata           |
+---------------+---------------+
                |
                v
+-------------------------------+
|       Local JSON Storage      |
| data/samples/                 |
| data/downloaded/              |
| Sample files and metadata     |
+-------------------------------+

+-------------------------------+
| Conversation Store            |
| Session-scoped in-memory data |
| Maximum 24 role/content msgs  |
+-------------------------------+
```

### Component responsibilities

  -----------------------------------------------------------------------
| Component | Responsibility |
| --- | --- |
| Browser interface | Displays application pages and |
                                      collects user input

  Flask application                   Serves pages, validates requests,
                                      and routes tasks

  Language detector                   Provides language hints using
                                      script checks and `langdetect`

  Prompt builder                      Creates task-specific instructions
                                      for Gemini

  Gemini service                      Generates text responses and
                                      transcribes uploaded audio

  Conversation store                  Holds bounded recent turns for each
                                      session in process memory

  Dataset manager                     Streams bounded dataset samples
                                      from Hugging Face

  Local JSON storage                  Stores acquired sample records and
                                      dataset status metadata
  -----------------------------------------------------------------------

### Local and external components

The Flask application, browser interface, in-memory conversation state,
and cached dataset samples operate locally. Gemini inference and Hugging
Face dataset access require external network services.

The application is therefore locally hosted, but it is not completely
offline.

------------------------------------------------------------------------

## 7. Technology Stack

  -----------------------------------------------------------------------
| Technology | Role |
| --- | --- |
| Python | Backend programming language |

  Flask                               Web server, page rendering, and API
                                      routes

  Google Gemini API                   Generative text responses and audio
                                      transcription

  Google Gen AI Python SDK            Python integration with Gemini

  python-dotenv                       Loading environment variables from
                                      a `.env` file

  langdetect                          Probabilistic language
                                      identification

  Hugging Face Datasets               Dataset streaming and sample
                                      retrieval

  HTML                                Page structure

  CSS                                 Interface styling

  JavaScript                          Browser interactions and API
                                      requests

  Web Speech API                      Browser-native speech recognition

  MediaRecorder API                   Microphone recording fallback

  JSON                                Local dataset samples and status
                                      metadata

  Python unittest/test suite          Local application validation
  -----------------------------------------------------------------------

The research paper identifies `gemini-3-flash-preview` as the configured
model identifier at the time of implementation. Model availability,
supported capabilities, quotas, and identifiers can change. Configure a
model that is currently available to the API key and supported by the
installed SDK.

------------------------------------------------------------------------

## 8. Research Datasets

Five complementary datasets are identified in the research paper. They
address different evaluation dimensions and must not be treated as
interchangeable.

  -----------------------------------------------------------------------
  Dataset                 Primary purpose         Potential use in Vaani
                                                  AI
  ----------------------- ----------------------- -----------------------
  IndicTalk               Multilingual,           Dialogue-context and
                          multi-turn,             code-mixing evaluation
                          persona-oriented, and   
                          code-mixed conversation 

  Samanantar              English--Indic parallel Reference-based
                          text                    translation evaluation

  FLORES-200              Controlled multilingual Comparable multilingual
                          translation benchmark   translation testing

  IN22-Conv               Conversational          Dialogue-oriented
                          translation across      translation evaluation
                          Indic languages         

  IndicVoices             Multilingual Indian     Speech and
                          speech resources        transcription
                                                  evaluation
  -----------------------------------------------------------------------

### 8.1 IndicTalk

IndicTalk is a multilingual conversational resource with conversation,
persona, script, and code-mixing annotations. Its multi-turn structure
can support evaluation of dialogue-context handling and language/script
variation.

**Potential evaluation:** whether the assistant preserves context,
responds appropriately to code-mixed input, and handles different
scripts.

### 8.2 Samanantar

Samanantar is an English-centric parallel corpus collection for eleven
Indic languages. The associated study reports 49.7 million
English--Indic sentence pairs.

**Potential evaluation:** select appropriate reference pairs and compare
generated translations against them. A small streamed sample is not a
substitute for the original corpus or a representative test split.

### 8.3 FLORES-200

FLORES-200 provides a controlled multilingual translation benchmark
covering 200 languages. Its dataset card describes 3,001 sentences and
separate development, development-test, and hidden-test splits.

**Potential evaluation:** controlled translation comparisons across
language directions. Preserve the intended split boundaries and avoid
training/test contamination.

### 8.4 IN22-Conv

IN22-Conv is the conversational subset of the IN22 translation
benchmark. The cited dataset card describes 1,503 sentences across 22
Indic languages and 506 translation directions.

**Potential evaluation:** casual dialogue translation and cross-language
meaning preservation. Repository access may require acceptance of
dataset terms.

### 8.5 IndicVoices

IndicVoices is a multilingual speech resource. The cited paper reports
7,348 hours of read, extempore, and conversational audio from 16,237
speakers across 145 districts at the time of publication.

**Potential evaluation:** speech transcription across languages and
recording conditions. The Vaani AI prototype does not download the full
audio collection and does not report speech-recognition accuracy.

### Why use all five resources?

Together, these resources cover:

-   Conversational coherence --- IndicTalk.
-   Sentence-level parallel translation --- Samanantar.
-   Controlled multilingual translation --- FLORES-200.
-   Conversational translation --- IN22-Conv.
-   Speech and transcription diversity --- IndicVoices.

Each dataset has its own license, access conditions, splits, annotation
structure, and suitable metrics. Any combined evaluation must document
how the resources are sampled and mapped.

> **Important research distinction:** These datasets are evaluation
> resources in this project. The research paper explicitly states that
> they are not used to train or fine-tune Gemini. At paper preparation
> time, the local cache contained zero samples from all five resources.

------------------------------------------------------------------------

## 9. Application Workflow

### 9.1 Chat workflow

1.  The user opens the chat page.
2.  The browser sends the message and selected response-language
    preference to Flask.
3.  Flask validates the request.
4.  If automatic language selection is used, the language detector
    provides a language hint.
5.  The backend retrieves the session's recent conversation turns.
6.  The prompt builder combines instructions, prior turns, and the
    current message.
7.  Flask sends the request to Gemini through the Google Gen AI SDK.
8.  The generated response is returned to the browser.
9.  After a successful response, the user and assistant turns are added
    to the session's in-memory history.

### 9.2 Translation workflow

1.  The user enters source text.
2.  The user selects source and target languages.
3.  Flask validates the request.
4.  A translation-specific prompt asks Gemini to preserve meaning, tone,
    names, and numbers.
5.  The translated output is returned to the interface.

### 9.3 Summarization workflow

1.  The user provides text to summarize.
2.  The user chooses short or detailed output and a destination
    language.
3.  Flask prepares a summarization prompt.
4.  Gemini generates the summary.
5.  The result is displayed to the user.

### 9.4 Explanation workflow

1.  The user submits a topic or passage.
2.  The user chooses an explanation style.
3.  Flask prepares the corresponding task prompt.
4.  Gemini generates the explanation.
5.  The response is displayed in the selected style.

### 9.5 Dataset workflow

1.  The user opens the dataset section.
2.  The application displays dataset adapter status and local cache
    counts.
3.  The selected adapter attempts to access its configured Hugging Face
    repository.
4.  The adapter streams a bounded number of records rather than loading
    the full corpus.
5.  Successfully acquired records and metadata are saved locally.
6.  The dashboard displays the local status and number of cached
    records.

Access restrictions, authentication, repository changes, and schema
differences may cause an adapter to fail. A successful infrastructure
check is not a dataset-quality result.

------------------------------------------------------------------------

## 10. Requirements

### Software requirements

-   Windows, Linux, or macOS with a supported Python installation.
-   Python environment compatible with the installed Flask, Google Gen
    AI SDK, and Hugging Face Datasets versions.
-   Git, if cloning the project repository.
-   A Google Gemini API key.
-   Internet connectivity for Gemini inference and Hugging Face dataset
    access.
-   A modern browser for the web interface.
-   Microphone permission and browser support for speech input.

The paper describes development and testing on Windows using a Python
virtual environment. It does not require Docker or a locally installed
large language model.

### External accounts and access

-   **Google AI / Gemini API:** required for model-backed chat and text
    tasks, and for the server-side audio transcription path.
-   **Hugging Face:** required for dataset access. Some repositories may
    require authentication or acceptance of terms.

------------------------------------------------------------------------

## 11. Installation and Setup

The research paper describes the technology stack and local execution
approach, but does not specify the exact repository entry-point
filename, route URLs, or every environment-variable name. The commands
below show a conventional Flask setup. If the source repository uses
different filenames or variable names, use the names defined by that
codebase.

### Step 1: Clone the repository

``` bash
git clone <YOUR_REPOSITORY_URL>
cd <YOUR_REPOSITORY_FOLDER>
```

If the project files are already on your computer, open the project
folder in VS Code instead.

### Step 2: Create a virtual environment

On Windows:

``` bash
python -m venv venv
venv\Scripts\activate
```

On macOS or Linux:

``` bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Upgrade pip

``` bash
python -m pip install --upgrade pip
```

### Step 4: Install dependencies

If the repository contains `requirements.txt`:

``` bash
pip install -r requirements.txt
```

If it does not, install the packages used by the implementation and pin
compatible versions after verifying the code:

``` bash
pip install Flask python-dotenv google-genai datasets langdetect
```

The frontend may use browser-native APIs and local JavaScript/CSS
assets. Install any additional dependencies specified by the actual
repository.

### Step 5: Create the environment file

Create a `.env` file in the backend project root. Use the exact
environment-variable names expected by the application code. A
conventional example is:

``` env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3-flash-preview
FLASK_SECRET_KEY=replace_with_a_long_random_secret
```

The model identifier above is the one reported in the paper at
implementation time. If it is no longer available to your account, use a
currently supported model and update the configuration accordingly.

**Do not commit `.env` to Git.** Add it to `.gitignore`.

### Step 6: Verify the project configuration

Before starting the server, check that:

-   The backend loads environment variables.
-   The Gemini API key is read on the server side.
-   The configured model is accessible to the API key.
-   Dataset repository identifiers and configurations match the official
    dataset repositories.
-   The local data directories can be created and written.
-   The Flask session secret is configured.
-   The frontend points to the correct backend routes.

------------------------------------------------------------------------

## 12. Environment Configuration

The paper confirms server-side environment-file handling for the Gemini
API key but does not publish the exact variable names used in the
implementation. The following names are a recommended convention; they
must match the names read by your actual backend.

  --------------------------------------------------------------------------
| Variable | Purpose | Example |
| --- | --- | --- |
| `GEMINI_API_KEY` | Secret API credential | `your_api_key` |

  `GEMINI_MODEL`          Configured Gemini model `gemini-3-flash-preview`
                          identifier              

  `FLASK_SECRET_KEY`      Flask session signing   A long random value
                          secret                  
  --------------------------------------------------------------------------

### Example `.env.example`

``` env
GEMINI_API_KEY=replace_with_your_api_key
GEMINI_MODEL=gemini-3-flash-preview
FLASK_SECRET_KEY=replace_with_a_random_secret
```

Keep `.env.example` free of real credentials. Commit the example file,
not the actual `.env`.

### Suggested `.gitignore`

``` gitignore
venv/
.venv/
__pycache__/
*.py[cod]
.env
.pytest_cache/
.coverage
data/samples/
data/downloaded/
```

If the project intentionally versions small, license-compliant sample
files, adjust the data exclusions deliberately rather than committing
cached data by accident.

------------------------------------------------------------------------

## 13. Running the Application

Activate the virtual environment first.

### Option A: Run the application's Python entry point

If the repository entry point is `app.py`:

``` bash
python app.py
```

If the entry point has another name, replace `app.py` with the actual
filename.

### Option B: Run using Flask CLI

If the Flask application object is named `app` inside `app.py`:

Windows Command Prompt:

``` bash
set FLASK_APP=app.py
flask run --debug
```

PowerShell:

``` powershell
$env:FLASK_APP = "app.py"
flask run --debug
```

macOS or Linux:

``` bash
export FLASK_APP=app.py
flask run --debug
```

Open the local address printed by Flask in the terminal (commonly
`http://127.0.0.1:5000/`).

> Run only one development server instance while testing the in-memory
> conversation store. Flask's development server is for local
> development, not public production deployment.

------------------------------------------------------------------------

## 14. Using the Application

The paper describes the following application views:

  -----------------------------------------------------------------------
| View | Purpose |
| --- | --- |
| Landing page | Entry point to the application |

  Chat                                Multilingual conversation with
                                      recent-turn context

  Translation                         Translation between selected
                                      languages

  Summarization                       Short or detailed summaries

  Explanation                         Beginner-friendly, simple,
                                      step-by-step, or detailed
                                      explanations

  Datasets                            Dataset adapter status and local
                                      sample counts

  Settings                            Application and language-related
                                      settings
  -----------------------------------------------------------------------

Exact page labels and route paths depend on the implementation.

### Suggested usage examples

These are example inputs for manually exploring the interface, not
reported benchmark cases.

**Kannada chat**

``` text
ನಮಸ್ಕಾರ! ಕೃತಕ ಬುದ್ಧಿಮತ್ತೆ ಎಂದರೇನು?
```

**Romanized Kannada**

``` text
Nimage hegide? Machine learning andre enu?
```

**Code-mixed input**

``` text
Explain cloud computing in simple Kannada with one example.
```

**Translation request**

``` text
Translate this sentence from English to Kannada:
"Technology should be accessible to everyone."
```

**Summarization request**

``` text
Summarize the following passage in simple Hindi.
```

**Explanation request**

``` text
Explain neural networks step by step for a beginner.
```

The quality of the output depends on the model, prompt, language, input
style, and service conditions. These examples do not establish accuracy.

------------------------------------------------------------------------

## 15. Dataset Streaming and Local Cache

The dataset manager uses Hugging Face Datasets streaming to avoid
materializing entire datasets. It attempts to retrieve only a bounded
number of records and stores successful results and status information
in local JSON files.

The paper identifies these local directories:

``` text
data/
├── samples/
└── downloaded/
```

The current configuration described in the paper uses a default sample
limit of 25. The exact file naming convention and per-dataset schema
depend on the adapter implementation.

### Dataset integration checklist

For each dataset:

1.  Confirm the official repository identifier.
2.  Confirm the dataset configuration and available splits.
3.  Read the dataset card and license.
4.  Check whether authentication or acceptance of repository terms is
    required.
5.  Use streaming where supported.
6.  Retrieve only the configured bounded sample.
7.  Record the dataset revision, configuration, split, and retrieval
    date.
8.  Save a status record and the successfully acquired sample count.
9.  Inspect the saved records before designing an evaluation.
10. Report failures and unavailable datasets explicitly.

### Interpreting cache counts

A local count of zero means that no records are currently cached by the
application. It does not mean that the original dataset contains zero
records.

The paper reports zero cached samples for IndicTalk, Samanantar,
FLORES-200, IN22-Conv, and IndicVoices at the time of paper preparation.
Do not claim that these datasets were successfully downloaded unless the
current application state confirms it.

### Dataset access and licensing

Dataset licenses and access requirements differ. Follow the official
dataset cards and terms. Do not redistribute records unless the
applicable license permits it. Record the exact dataset revision used in
any future experiment.

------------------------------------------------------------------------

## 16. Speech Input Workflow

The speech workflow has two paths.

### Path 1: Browser-native speech recognition

The browser first attempts its native Speech Recognition interface
through the Web Speech API. Browser support and recognition-service
behavior vary.

### Path 2: Audio upload fallback

If the browser reports a network or speech-service error:

1.  The browser captures microphone input using `MediaRecorder`.
2.  The client stops a recording after 30 seconds.
3.  The recorded audio is submitted to the local Flask transcription
    endpoint.
4.  The backend validates the media type and upload size.
5.  The server rejects unsupported media types and uploads exceeding 8
    MiB.
6.  The audio is submitted to Gemini as multimodal input for
    transcription.
7.  The transcription result is returned to the browser.

Speech synthesis is browser-native. The application does not store audio
as a persistent user recording.

### Speech limitations

Transcription may fail due to microphone permissions, browser
compatibility, network availability, model-service capacity, audio
format, background noise, or accent variation. The paper does not report
WER, CER, or a controlled speech-quality score.

------------------------------------------------------------------------

## 17. Conversation Context Management

The conversation store is session-scoped and held in process memory.

-   It retains up to 24 role/content messages per session.
-   Previous turns are converted into Gemini content roles before a chat
    request.
-   The current message is appended to the prompt.
-   User and assistant turns are saved after a successful response.
-   No database is required for this prototype.

### Important behavior

Because conversation history is stored in process memory:

-   Restarting the server clears the history.
-   The history is not durable.
-   The implementation is not a multi-process session database.
-   Running multiple workers can cause inconsistent session context.

For a production system, use a durable session store with appropriate
access controls, retention rules, and privacy protections.

------------------------------------------------------------------------

## 18. API and Backend Design

The research paper describes JSON endpoints for chat and text tasks and
a multipart audio endpoint for transcription. It does not list exact
route paths, HTTP methods, or request/response schemas. Those must be
taken from the source code rather than inferred from this README.

### Backend responsibilities

-   Serve the application pages.
-   Validate required request fields.
-   Route requests to the appropriate task handler.
-   Detect or accept the requested language.
-   Construct task-specific prompts.
-   Call Gemini through the Google Gen AI SDK.
-   Maintain bounded in-memory conversation history.
-   Validate audio upload type and size.
-   Stream bounded dataset samples.
-   Save local dataset samples and status metadata.
-   Return explicit client or service errors when a request fails.

### Error handling principles

The prototype is designed to report validation and service failures
explicitly instead of returning a successful-looking placeholder
response. When documenting or extending the backend, preserve this
distinction between a successful result and a failed or unavailable
service.

------------------------------------------------------------------------

## 19. Testing and Validation

The research paper reports a local Python unit suite containing eleven
tests.

### Reported test coverage

The tests cover:

-   Rendered application pages.
-   Required-field validation.
-   Dataset-card count.
-   Transcription upload validation.
-   WAV silence rejection.
-   The transcription route using a mocked Gemini response.

The paper reports six tested application routes/pages and eleven passing
local unit tests.

### Reported implementation observations

| Check | Observed result in the paper |
| --- | --- |
| Local unit tests | 11 passed |
| Rendered application pages | 6 routes tested |
| Dataset adapters represented | 5 resources |
| Cached IndicTalk samples | 0 |
| Cached Samanantar samples | 0 |
| Cached FLORES-200 samples | 0 |
| Cached IN22-Conv samples | 0 |
| Cached IndicVoices samples | 0 |
| Translation benchmark scores | Not measured |
| Language-identification benchmark scores | Not measured |
| Speech WER/CER | Not measured |
| Live audio transcription quality | Not measured |

These tests establish selected application-path behavior. They do not
establish multilingual accuracy, fairness, robustness, or superiority
over another model.

### Running tests

The paper does not specify the test command or test filename. Use the
command supported by the repository. For a standard Python `unittest`
layout, a common discovery command is:

``` bash
python -m unittest discover -s tests -v
```

If the repository uses another test framework or directory, follow its
test configuration.

------------------------------------------------------------------------

## 20. Evaluation Methodology

A future evaluation should be reproducible, language-aware, and
separated by task. Dataset revision, configuration, split, language
direction, sample count, model identifier, prompt version, decoding
settings, API date, and failure count should be recorded.

Test examples should be held out from prompt development. Report results
per language and direction rather than relying only on a pooled average.
Macro-averaging is important when language subsets are unbalanced.

### 20.1 Language identification

Recommended measures:

-   Precision.
-   Recall.
-   F1-score.
-   Macro-F1.
-   Confusion matrix.

Separate results for:

-   Native-script input.
-   Romanized input.
-   Short messages.
-   Code-mixed input.

### 20.2 Translation

Recommended measures:

-   sacreBLEU.
-   chrF.
-   Blinded bilingual human judgments of adequacy and fluency.

Use valid reference translations and document the dataset split and
language direction.

### 20.3 Conversational translation

Preserve conversation boundaries. Evaluate turn-level meaning and
dialogue consistency in addition to sentence-level overlap.

### 20.4 Speech transcription

Recommended measures:

-   Word Error Rate (WER).
-   Character Error Rate (CER).

Stratify results by language and recording condition.

The standard WER formula is:

``` text
WER = (S + D + I) / N
```

Where:

-   `S` = substitutions.
-   `D` = deletions.
-   `I` = insertions.
-   `N` = number of words in the reference transcript.

### 20.5 Summarization and simplification

Use factuality and human comprehensibility assessments in addition to
lexical metrics.

### 20.6 Reporting requirements

A benchmark report should include:

-   Dataset name and exact revision.
-   Configuration and split.
-   Language and direction.
-   Number of examples.
-   Model identifier and API date.
-   Prompt version and decoding settings.
-   Failure and skipped-example counts.
-   Metric definitions and implementation.
-   Confidence intervals where appropriate.
-   Human-evaluation procedure, if used.

**Current status:** The research paper proposes this evaluation
methodology but reports no completed language-quality benchmark
measurements.

------------------------------------------------------------------------

## 21. Security and Privacy

### API key protection

-   Store the Gemini API key in a server-side `.env` file.
-   Do not put API credentials in HTML, JavaScript, or other browser
    assets.
-   Do not commit `.env` to source control.
-   Do not print or expose the full credential in status pages or logs.
-   Display only a masked credential status where needed.

### Audio upload controls

-   Validate uploaded media types.
-   Enforce the 8 MiB server-side upload limit described in the paper.
-   Keep the 30-second client recording limit.
-   Reject unsupported or invalid uploads.
-   Avoid retaining recordings unless a separately documented feature
    and consent process are introduced.

### Dataset handling

-   Follow each dataset's license and access conditions.
-   Respect gated repository requirements.
-   Store only the samples needed for the documented purpose.
-   Record dataset revisions and retrieval details.

### User privacy

Gemini is an external service. Text and audio submitted for inference
leave the local machine and are subject to the provider's current terms
and data practices. Users should avoid submitting sensitive personal
information.

### Production security limitations

The research paper identifies the following requirements before public
multi-user deployment:

-   Hardened production server.
-   Rate limiting.
-   CSRF protections.
-   Durable session management.
-   Dependency pinning.
-   Explicit privacy and data-retention policy.

The prototype's development Flask server, in-memory state, and limited
request controls are not suitable as-is for a public production service.

------------------------------------------------------------------------

## 22. Known Limitations

1.  **Romanized language detection:** Short Romanized and code-mixed
    messages remain difficult to identify reliably.
2.  **Script heuristic coverage:** Selected character checks do not
    cover every language, spelling, name, or mixed-script case.
3.  **Prompt dependence:** Prompt instructions cannot guarantee correct
    facts, faithful translation, or consistent output language.
4.  **External model dependency:** Gemini availability, quota, latency,
    and supported capabilities depend on the provider.
5.  **Dataset access:** Some dataset repositories may require
    authentication, acceptance of terms, or configuration changes.
6.  **Schema differences:** The five resources have different
    structures, annotations, splits, and licenses.
7.  **No completed dataset evaluation:** The paper reports zero cached
    records for all five resources at preparation time.
8.  **No quality benchmark:** Translation, detection, summarization, and
    speech-quality scores were not measured.
9.  **In-memory context:** Server restarts clear conversation history,
    and the store is not designed for multiple workers.
10. **Speech variability:** Browser support, microphones, accents,
    noise, and network conditions can affect transcription.
11. **Not production-hardened:** Additional security, privacy,
    persistence, and operational controls are required for public
    deployment.

------------------------------------------------------------------------

## 23. Troubleshooting

  ------------------------------------------------------------------------
| Problem | Possible cause | Suggested action |
| --- | --- | --- |
| Flask command is not | Virtual environment is | Activate the |
| found | not active or Flask is | environment and install |
| not installed | the project |  |
                                                   dependencies

  Gemini API request      Missing/invalid key,     Check server-side
  fails                   unavailable model,       environment
                          quota, or network issue  configuration, model
                                                   access, quota, and
                                                   connectivity

  Environment variables   `.env` is missing, in    Check the backend's
  are empty               the wrong directory, or  environment-variable
                          variable names do not    names and dotenv
                          match the code           loading

  Dataset adapter fails   Gated repository,        Review the official
                          missing authentication,  dataset card and
                          changed configuration,   adapter configuration
                          or schema mismatch       

  Dataset count remains   No records were          Inspect adapter status
  zero                    successfully cached      and logs; do not report
                                                   a successful download

  Language is detected    Short text,              Select the response
  incorrectly             Romanization, names, or  language manually and
                          code mixing              treat detection as a
                                                   hint

  Browser speech          Unsupported browser,     Grant microphone access
  recognition fails       permission issue, or     and use the
                          speech-service/network   audio-upload fallback
                          error                    if available

  Audio upload is         Unsupported media type   Use a supported
  rejected                or file exceeds 8 MiB    recording format and
                                                   remain within the
                                                   upload limit

  Conversation context    Flask process restarted  This is expected for
  disappears              or in-memory state was   the prototype; durable
                          cleared                  storage requires an
                                                   implementation change

  Response language is    Prompt instructions are  Explicitly select the
  inconsistent            not a hard constraint    response language and
                                                   review the output
  ------------------------------------------------------------------------

For unresolved issues, inspect the Flask terminal output and the
relevant backend handler. Do not expose API keys or private user data
when sharing logs.

------------------------------------------------------------------------

## 24. Future Enhancements

The research paper identifies the following next steps:

1.  Validate every dataset adapter against its official repository
    configuration.
2.  Download and version a small, license-compliant sample from each
    accessible dataset.
3.  Implement reproducible per-language evaluation metrics.
4.  Conduct bilingual human review of translation and generated
    responses.
5.  Improve language identification for Romanized and code-mixed inputs.
6.  Persist sessions safely if durable context is required.
7.  Test speech transcription under controlled acoustic conditions.
8.  Document privacy, latency, and service-failure trade-offs.
9.  Freeze model and dataset versions for comparative experiments.

Additional production work would be required before exposing the
application to multiple public users.

------------------------------------------------------------------------

## 25. Research Contribution

The research work presents three main contributions:

1.  **Lightweight architecture:** A practical architecture combining
    language identification, prompt-guided multilingual generation, and
    bounded conversational context.
2.  **Task-specific interaction paths:** A common interface for chat,
    translation, summarization, explanation, and optional audio
    transcription, with their current limits documented.
3.  **Dataset-aware evaluation plan:** A transparent evaluation approach
    that distinguishes verified software behavior from unmeasured
    language-quality performance.

The central contribution is the integration design and the transparent
evaluation framework---not a claim that a new foundation model was
trained or that multilingual benchmark performance was achieved.

------------------------------------------------------------------------

## 26. References

The following references are drawn from the research paper.

1.  G. Ramesh et al., "Samanantar: The largest publicly available
    parallel corpora collection for 11 Indic languages,"
    arXiv:2104.05596, 2021.\
    https://arxiv.org/abs/2104.05596

2.  Meta, "FLORES-200 dataset card," Hugging Face Datasets.\
    https://huggingface.co/datasets/facebook/flores

3.  J. Gala et al., "IndicTrans2: Towards high-quality and accessible
    machine translation models for all 22 scheduled Indian languages,"
    arXiv:2305.16307, 2023.\
    https://arxiv.org/abs/2305.16307

4.  LingoIITGN, "IndicTalk: Multilingual conversational dataset,"
    Hugging Face Datasets.\
    https://huggingface.co/datasets/LingoIITGN/IndicTalk

5.  T. Javed et al., "IndicVoices: Towards building an inclusive
    multilingual speech dataset for Indian languages," arXiv:2403.01926,
    2024.\
    https://arxiv.org/abs/2403.01926

6.  NLLB Team et al., "No language left behind: Scaling human-centered
    machine translation," arXiv:2207.04672, 2022.\
    https://arxiv.org/abs/2207.04672

7.  AI4Bharat, "IN22-Conv dataset card," Hugging Face Datasets.\
    https://huggingface.co/datasets/ai4bharat/IN22-Conv

8.  Hugging Face, "Load," Datasets documentation.\
    https://huggingface.co/docs/datasets/loading

9.  Google, "Gemini 3 Flash preview," Gemini API documentation.\
    https://ai.google.dev/gemini-api/docs/models/gemini-3-flash-preview

10. M. Nakatani, "langdetect: Language detection library ported from
    Google's language-detection," GitHub repository.\
    https://github.com/Mimino666/langdetect

11. MDN Web Docs, "Web Speech API," Mozilla.\
    https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API

12. Google, "Google Gen AI Python SDK," GitHub repository.\
    https://github.com/googleapis/python-genai

------------------------------------------------------------------------

## 27. Authors

**Suhas N**\
USN: 1MS23IS129

**Thilak M**\
USN: 1MS23IS134

**Sai Soumya**\
USN: 1MS23IS110

**Course:** Skill Enhancement Course: Generative AI (ISL75)

**Department:** Information Science and Engineering\
**Institution:** Ramaiah Institute of Technology

------------------------------------------------------------------------

## 28. Disclaimer

Vaani AI is an academic software prototype. Generated content may be
inaccurate, incomplete, or inconsistent across languages. It must not be
treated as verified legal, medical, financial, or other professional
advice. Translation and transcription outputs should be independently
reviewed for important use cases.

The dataset integrations are subject to the official terms, licenses,
access restrictions, and revisions of their respective providers. The
implementation and evaluation status described in this README reflects
the accompanying research paper; verify the current repository state
before making claims about successful dataset downloads, test results,
or model performance.
