# Structured Output AI Assistant

## Project Overview

This project implements an offline student service desk assistant.
It classifies student questions into four categories and generates
structured JSON responses.

## Categories

- library
- exams
- laboratory
- other

## Features

- Zero-shot prompt (V1)
- Few-shot prompt (V2)
- Three few-shot examples, including an out-of-domain example
- JSON response validation
- Invalid category and empty response detection
- Basic privacy guardrail for restricted student-record requests
- 12-message evaluation dataset
- 8-message held-out dataset
- Automated validation tests
- Evaluation report saved as CSV

## Technology Used

- Python 3.14.7
- JSON
- CSV
- Regular expressions
- Python unittest

No external libraries or API keys are required.

## Project Structure

```text
structured-output-ai-assistant/
|
|-- main.py
|-- prompts.py
|-- validator.py
|-- mock_llm.py
|-- test_dataset.csv
|-- heldout_dataset.csv
|-- test_validation.py
|-- evaluation.csv
|-- README.md
|-- requirements.txt