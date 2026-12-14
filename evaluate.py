
import json
import time
from pathlib import Path
from google.genai.errors import ServerError, ClientError

from agent import ask_agent
from evaluation_questions import evaluation_questions

results_file = Path("evaluation_results.json")

# Load previously completed results
if results_file.exists():
    with open(results_file, "r", encoding="utf-8") as file:
        results = json.load(file)
else:
    results = []

completed_ids = {item["id"] for item in results}

for item in evaluation_questions:
    question_id = item["id"]
    question = item["question"]

    if question_id in completed_ids:
        print(f"Skipping Question {question_id}: Already completed")
        continue

    print(f"\nEvaluating Question {question_id}/20")
    print(f"Question: {question}")

    answer = None

    # Retry API failures up to 3 times
    for attempt in range(3):
        try:
            answer = ask_agent(question)
            break

        except (ServerError, ClientError) as e:
            print(f"API error on attempt {attempt + 1}: {e}")

            if attempt < 2:
                print("Waiting 30 seconds before retrying...")
                time.sleep(30)
            else:
                print("Question failed after 3 attempts.")

    if answer is None:
        continue

    # Save the answer
    results.append({
        "id": question_id,
        "question": question,
        "answer": answer
    })

    with open(results_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    completed_ids.add(question_id)

    print(f"Question {question_id} saved.")

    if question_id != 20:
        print("Waiting 25 seconds before the next question...")
        time.sleep(25)

print("\nEvaluation completed!")
print(f"Total completed: {len(results)}")

