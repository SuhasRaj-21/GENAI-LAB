DATASET = {
    "id": "indic_talk", "name": "IndicTalk",
    "source": "https://huggingface.co/datasets/LingoIITGN/IndicTalk",
    "description": "Multi-turn and code-mixed Indian-language conversations.",
    "languages": ["Kannada","Hindi","Tamil","Telugu","Malayalam","Bengali","Gujarati","Marathi","Odia"],
}

def load_streaming(manager, limit=25):
    from datasets import load_dataset
    try:
        dataset = load_dataset(DATASET["source"].rsplit("/", 1)[-1] if False else "LingoIITGN/IndicTalk", split="train", streaming=True)
        rows = []
        for index, row in enumerate(dataset):
            if index >= limit:
                break
            rows.append({key: str(value)[:2000] for key, value in row.items()})
        return manager.save_samples(DATASET["id"], rows), None
    except Exception as exc:
        manager.set_error(DATASET["id"], str(exc))
        return 0, str(exc)
