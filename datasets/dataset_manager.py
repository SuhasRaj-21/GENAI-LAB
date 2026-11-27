import json
from pathlib import Path
from config import BASE_DIR, SAMPLE_LIMIT

class DatasetManager:
    def __init__(self):
        self.metadata_dir = BASE_DIR / "data" / "downloaded"
        self.sample_dir = BASE_DIR / "data" / "samples"
        self.metadata_dir.mkdir(parents=True, exist_ok=True)
        self.sample_dir.mkdir(parents=True, exist_ok=True)

    def save_samples(self, dataset_id, rows):
        path = self.sample_dir / f"{dataset_id}.json"
        path.write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
        meta = self._metadata_path(dataset_id)
        existing = json.loads(meta.read_text(encoding="utf-8")) if meta.exists() else {}
        existing.update({"dataset_id": dataset_id, "loaded_samples": len(rows), "status": "downloaded" if rows else "unavailable"})
        meta.write_text(json.dumps(existing, ensure_ascii=False, indent=2), encoding="utf-8")
        return len(rows)

    def load_samples(self, dataset_id):
        path = self.sample_dir / f"{dataset_id}.json"
        if not path.exists():
            return []
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []

    def metadata(self, dataset_id):
        path = self._metadata_path(dataset_id)
        if not path.exists():
            return {"dataset_id": dataset_id, "loaded_samples": 0, "status": "not_downloaded"}
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return {"dataset_id": dataset_id, "loaded_samples": 0, "status": "unavailable"}

    def set_error(self, dataset_id, message):
        meta = self.metadata(dataset_id)
        meta.update({"dataset_id": dataset_id, "status": "unavailable", "error": message})
        self._metadata_path(dataset_id).write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    def _metadata_path(self, dataset_id):
        return self.metadata_dir / f"{dataset_id}.json"
