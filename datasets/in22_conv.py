DATASET = {
    "id": "in22_conv", "name": "IN22-Conv",
    "source": "https://huggingface.co/datasets/ai4bharat/IN22-Conv",
    "description": "Conversational translation evaluation dataset.",
    "languages": ["English","Kannada","Hindi","Tamil","Telugu","Malayalam","Bengali","Marathi","Gujarati","Punjabi","Odia","Assamese"],
}

def load_streaming(manager, limit=25):
    from datasets import load_dataset
    try:
        dataset = load_dataset("ai4bharat/IN22-Conv", split="conv", streaming=True)
        rows = []
        for index, row in enumerate(dataset):
            if index >= limit:
                break
            rows.append({key: str(value)[:2000] for key, value in row.items()})
        return manager.save_samples(DATASET["id"], rows), None
    except Exception as exc:
        manager.set_error(DATASET["id"], str(exc))
        return 0, str(exc)
