import csv
import json
import sys

from prompts import build_prompt
from validator import validate_response
from mock_llm import generate_mock_response, check_restricted_request


def get_response(question):
    restricted_response = check_restricted_request(question)

    if restricted_response is not None:
        return restricted_response

    return generate_mock_response(question)


def run_assistant():
    print("=" * 50)
    print("STRUCTURED OUTPUT AI ASSISTANT")
    print("Student Service Desk")
    print("=" * 50)

    print("\nExecution Mode: OFFLINE MOCK")
    print("No real LLM or external API is connected.")

    version = input("\nChoose prompt version (v1 / v2): ").strip().lower()

    if version not in ("v1", "v2"):
        print("Invalid version. Using v1.")
        version = "v1"

    print("\nPrompt version", version.upper(), "selected.")
    print("Enter 'exit' to stop the application.")

    while True:
        question = input("\nEnter your student question: ").strip()

        if question.lower() == "exit":
            print("Thank you for using the assistant!")
            break

        if not question:
            print("Please enter a nonempty question.")
            continue

        # Build the prompt, but do not send it to an actual LLM.
        prompt = build_prompt(question, version)

        print("\nPrompt constructed successfully.")
        print("Response generated using the offline mock.")

        response = get_response(question)

        try:
            result = validate_response(response)

            print("\n--- MOCK RESPONSE ---")
            print(json.dumps(result, indent=4))

            print("\n--- VALIDATION ---")
            print("Status: PASSED")
            print("Category:", result["category"])
            print("Reply:", result["reply"])

        except (ValueError, TypeError) as error:
            print("\n--- VALIDATION ---")
            print("Status: REJECTED")
            print("Error:", error)


def run_evaluation():
    input_files = ["test_dataset.csv", "heldout_dataset.csv"]
    results = []

    for filename in input_files:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                question = row["question"]
                expected = row["expected_category"]

                raw_response = get_response(question)

                try:
                    actual_result = validate_response(raw_response)
                    actual = actual_result["category"]
                    status = "PASSED" if actual == expected else "FAILED"

                except (ValueError, TypeError):
                    actual = "INVALID"
                    status = "REJECTED"

                results.append({
                    "test_id": row["test_id"],
                    "question": question,
                    "expected_category": expected,
                    "actual_category": actual,
                    "status": status
                })

    with open("evaluation.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "test_id",
            "question",
            "expected_category",
            "actual_category",
            "status"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    passed = sum(1 for row in results if row["status"] == "PASSED")
    total = len(results)

    print("\n========== EVALUATION REPORT ==========")
    print("Total test messages:", total)
    print("Passed:", passed)
    print("Failed or rejected:", total - passed)

    if total:
        accuracy = (passed / total) * 100
        print("Mock classification accuracy: {:.2f}%".format(accuracy))

    print("\nDetailed results saved in evaluation.csv")
    print("Note: These results evaluate keyword-based mock responses,")
    print("not the performance of a real LLM.")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--evaluate":
        run_evaluation()
    else:
        run_assistant()