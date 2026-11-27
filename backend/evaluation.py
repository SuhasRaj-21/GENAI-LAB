from backend.language_detector import detect_language

def language_detection_evaluation(rows):
    return {
        "tested": len(rows),
        "correct": 0,
        "accuracy": None,
        "status": "Pending - no labeled language field is available",
    }

def sample_distribution(rows_by_dataset):
    return {name: len(rows) for name, rows in rows_by_dataset.items()}
