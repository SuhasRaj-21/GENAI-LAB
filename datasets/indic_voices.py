DATASET = {
    "id": "indic_voices", "name": "IndicVoices",
    "source": "https://huggingface.co/datasets/ai4bharat/IndicVoices",
    "description": "Multilingual Indian speech corpus for voice interaction evaluation.",
    "languages": ["22 Indian languages","Kannada","Hindi","Tamil","Telugu","Malayalam","Bengali","Marathi","Gujarati","Punjabi"],
}

def load_streaming(manager, limit=25):
    from datasets import load_dataset
    try:
        dataset = load_dataset("ai4bharat/IndicVoices", "hi", split="train", streaming=True)
        rows = []
        for index, row in enumerate(dataset):
            if index >= limit:
                break
            allowed = {}
            for key, value in row.items():
                if key not in ("audio", "array", "bytes"):
                    allowed[key] = str(value)[:2000]
            rows.append(allowed)
        return manager.save_samples(DATASET["id"], rows), None
    except Exception as exc:
        manager.set_error(DATASET["id"], str(exc))
        return 0, str(exc)
