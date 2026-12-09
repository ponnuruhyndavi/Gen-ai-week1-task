import json

LABELS = {"library", "exams", "laboratory", "other"}


def validate_response(raw):
    obj = json.loads(raw)

    if not isinstance(obj, dict):
        raise ValueError("Response must be a JSON object")

    if set(obj.keys()) != {"category", "reply"}:
        raise ValueError("Response must contain only category and reply")

    if not isinstance(obj["category"], str):
        raise ValueError("Category must be a string")

    if obj["category"] not in LABELS:
        raise ValueError("Invalid category")

    if not isinstance(obj["reply"], str):
        raise ValueError("Reply must be a string")

    if not obj["reply"].strip():
        raise ValueError("Reply cannot be empty")

    return obj