
import csv
import re

STOPWORDS = {
    "how", "do", "i", "can", "you", "a", "an", "the",
    "is", "to", "my", "for", "of", "and", "in"
}

def get_keywords(text):
    words = re.findall(r"[a-z]+", text.lower())
    return {word for word in words if word not in STOPWORDS}


def retrieve_records(question, knowledge_base):
    question_words = get_keywords(question)
    matched_records = []
    best_score = 0

    if not question_words:
        return matched_records

    for record in knowledge_base:
        record_words = (
            get_keywords(record["intent"]) |
            get_keywords(record["question"])
        )

        score = len(question_words & record_words)

        if score > best_score:
            best_score = score
            matched_records = [record]
        elif score == best_score and score > 0:
            matched_records.append(record)

    return matched_records


def support_assistant(question, knowledge_base):
    if not question.strip():
        return "No verified answer is available.", "abstain", None

    records = retrieve_records(question, knowledge_base)

    if not records:
        return "No verified answer is available.", "abstain", None

    record = records[0]

    return (
        record["reference_answer"],
        record["expected_action"],
        record["case_id"]
    )


knowledge_base = []

with open("practice-data.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    knowledge_base = list(reader)

print("===== SUPPORT KNOWLEDGE ASSISTANT =====")

question = input("Enter your question: ")

response, action, case_id = support_assistant(
    question, knowledge_base
)

print("\nAssistant Response:", response)
print("Action:", action)

if case_id:
    print("Retrieved Record:", case_id)
