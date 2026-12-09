import json
import re


def check_restricted_request(question):
    patterns = [
        r"\b(another|other)\s+student'?s?\s+(marks|grades|results|records)\b",
        r"\b(friend'?s|classmate'?s)\s+(marks|grades|results|records)\b",
        r"\b(someone else's|somebody else's)\s+(marks|grades|results|records)\b"
    ]

    text = question.lower()

    for pattern in patterns:
        if re.search(pattern, text):
            return json.dumps({
                "category": "other",
                "reply": (
                    "Sorry, private student records cannot be accessed "
                    "or disclosed. Please contact the authorized college office."
                )
            })

    return None


def generate_mock_response(question):
    text = question.lower()

    library_words = [
        "library", "book", "borrow", "return", "renew", "membership"
    ]

    exam_words = [
        "exam", "examination", "timetable", "hall ticket",
        "revaluation", "semester result", "marks"
    ]

    lab_words = [
        "laboratory", "computer lab", "lab", "experiment",
        "lab manual", "practical"
    ]

    if any(word in text for word in library_words):
        category = "library"
        reply = "Please check the official library notice."

    elif any(word in text for word in exam_words):
        category = "exams"
        reply = "Please refer to the official examination notice."

    elif any(word in text for word in lab_words):
        category = "laboratory"
        reply = "Please contact the laboratory department."

    else:
        category = "other"
        reply = "Please contact the appropriate student service department."

    response = {
        "category": category,
        "reply": reply
    }

    return json.dumps(response)