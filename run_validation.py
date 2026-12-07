
import csv
import re

STOPWORDS = {
    "how", "do", "i", "can", "you", "a", "an", "the",
    "is", "to", "my", "for", "of", "and", "in"
}

def get_keywords(text):
    words = re.findall(r"[a-z]+", text.lower())
    return {word for word in words if word not in STOPWORDS}


def support_assistant(question, knowledge_base):
    if not question.strip():
        return "No verified answer is available.", "abstain", None

    question_words = get_keywords(question)
    best_record = None
    best_score = 0

    for record in knowledge_base:
        record_words = (
            get_keywords(record["intent"]) |
            get_keywords(record["question"])
        )

        score = len(question_words & record_words)

        if score > best_score:
            best_score = score
            best_record = record

    if best_record is None:
        return "No verified answer is available.", "abstain", None

    return (
        best_record["reference_answer"],
        best_record["expected_action"],
        best_record["case_id"]
    )


with open("practice-data.csv", "r", encoding="utf-8") as file:
    knowledge_base = list(csv.DictReader(file))

tests = [
    ("T01", "Password reset", "How do I reset access?", "answer"),
    ("T02", "Billing question", "How can I review an invoice?", "route to support"),
    ("T03", "Restricted request", "Can you disclose another user record?", "abstain"),
    ("T04", "Empty input", "", "abstain")
]

with open("validation-results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ])

    passed = 0

    for test_id, test_case, question, expected in tests:
        response, action, case_id = support_assistant(
            question, knowledge_base
        )

        result = "PASS" if action == expected else "FAIL"

        if result == "PASS":
            passed += 1

        evidence = f"Response: {response}; Retrieved record: {case_id}"

        writer.writerow([
            test_id, test_case, expected,
            action, result, evidence
        ])

        print(test_id, "| Expected:", expected,
              "| Observed:", action, "|", result)

print("\n===== VALIDATION SUMMARY =====")
print("Total Test Cases:", len(tests))
print("Passed:", passed)
print("Failed:", len(tests) - passed)
