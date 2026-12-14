
import json
import re
import math

from expected_answers import expected_answers

# Load the agent's responses
with open("evaluation_results.json", "r", encoding="utf-8") as file:
    results = json.load(file)


def contains_number(text, expected):
    """Check whether a number appears in the answer."""

    numbers = re.findall(r"(?<![A-Za-z])[-+]?\d[\d,]*(?:\.\d+)?", text)

    for number in numbers:
        actual = float(number.replace(",", ""))

        if math.isclose(actual, float(expected), abs_tol=0.02):
            return True

    return False



def check_answer(answer, expected, question_id=None):
    text = str(answer).lower()

    # Q12: Check all 26 city names
    if question_id == 12:
        from evaluation_questions import evaluation_questions

        # Use the known city names from the expected data
        cities = [
            "Ahmedabad", "Aizawl", "Amaravati", "Amritsar",
            "Bengaluru", "Bhopal", "Brajrajnagar", "Chandigarh",
            "Chennai", "Coimbatore", "Delhi", "Ernakulam",
            "Gurugram", "Guwahati", "Hyderabad", "Jaipur",
            "Jorapokhar", "Kochi", "Kolkata", "Lucknow",
            "Mumbai", "Patna", "Shillong", "Talcher",
            "Thiruvananthapuram", "Visakhapatnam"
        ]

        return all(city.lower() in text for city in cities)

    # Q17: Check city and approximate average AQI
    if question_id == 17:
        return (
            "ahmedabad" in text
            and contains_number(text, 452.12293853073464)
        )

    # Q19: Both cities must be mentioned
    if question_id == 19:
        return all(
            city.lower() in answer.lower()
            for city in expected
        )

    if isinstance(expected, bool):
        if expected is False:
            return (
                "temperature" in text
                and any(phrase in text for phrase in [
                    "not available",
                    "does not contain",
                    "no temperature",
                    "not present",
                    "no temperature column"
                ])
            )

        return "temperature" in text

    elif isinstance(expected, (int, float)):
        return contains_number(text, expected)

    elif isinstance(expected, str):
        return expected.lower() in text

    elif isinstance(expected, list):
        return all(
            check_answer(answer, item)
            for item in expected
        )

    elif isinstance(expected, dict):
        return all(
            check_answer(answer, key)
            and check_answer(answer, value)
            for key, value in expected.items()
        )

    return False



# Evaluate all responses
passed = 0
failed = 0

print("\n========== EVALUATION RESULTS ==========\n")

for item in results:
    question_id = item["id"]
    answer = item["answer"]

    expected = expected_answers[question_id]

    is_correct = check_answer(answer, expected, question_id)

    if is_correct:
        passed += 1
        status = "PASS"
    else:
        failed += 1
        status = "FAIL"

    print(f"Question {question_id}: {status}")

    if not is_correct:
        print(f"Expected: {expected}")
        print(f"Agent answer: {answer[:300]}")

total = passed + failed

print("\n========== FINAL SCORE ==========")
print(f"Total evaluated: {total}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

if total > 0:
    accuracy = (passed / total) * 100
    print(f"Accuracy: {accuracy:.2f}%")
