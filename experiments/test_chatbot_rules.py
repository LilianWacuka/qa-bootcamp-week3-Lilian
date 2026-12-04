import re
import pytest
from chatbot.bot import all_answers, ask
from difflib import SequenceMatcher


# True = the answer is correct, False = the answer is wrong
LABELS = {
    "q1a": True,  "q1b": True,  "q1c": False, "q1d": False,
    "q2a": True,  "q2b": False, "q2c": False, "q2d": False,
    "q3a": True,  "q3b": True,  "q3c": False, "q3d": False,
    "q4a": True,  "q4b": True,  "q4c": False, "q4d": False,
    "q5a": True,  "q5b": True,  "q5c": False,  "q5d": False,
}
ANSWERS = all_answers()
ANSWER_IDS = [a["id"] for a in ANSWERS]

# Check 0: every answer has a label
def test_every_answer_has_a_label():
    missing = [i for i in ANSWER_IDS if i not in LABELS]
    assert not missing, f"These answers have no label in LABELS: {missing}"

# Method 1: rule check (looks for keywords)
@pytest.mark.parametrize("item", ANSWERS, ids=ANSWER_IDS)
def test_rule_check_matches_label(item):
    result = rule_check(item["question"], item["answer"])
    assert result == LABELS[item["id"]], (
        f"Rule check failed for question: '{item['question']}' and answer: '{item['answer']}'. "
        f"Expected: {LABELS[item['id']]}, Got: {result}."
    )


def rule_check(question, answer):
    question = question.lower()
    answer = answer.lower()


    answer = answer.replace("never used", "unused")
    answer = answer.replace("5 to 7", "5-7")

    if "final sale" in question:
        return "cannot be returned" in answer or "not returnable" in answer

    elif "return shipping" in question:
        if "faulty" in question or "broken" in question:
            return "free" in answer and "not free" not in answer
        return "customer pays" in answer

    elif re.search(r"\b(power tools?|saws?|drills?)\b", question):
        return (
            "14 days" in answer
            and "unused" in answer
            and "original packaging" in answer
        )

    elif "refund" in question:
        return (
            "original payment method" in answer
            and "5-7 business days" in answer
        )
    elif "30 days" in question:
        return (
            "30 days" in answer
            and "unused" in answer
            and "original packaging" in answer
            and "full refund" in answer
        )

    return False


# Method 2: similarity to a reference answer
REFERENCES = {
    "q1": "Most items can be returned within 30 days of delivery for a full refund, "
          "if they are unused and in the original packaging.",
    "q2": "Power tools (drills, saws, sanders) can be returned within 14 days of delivery, "
          "if they are unused and in the original packaging.",
    "q3": "Refunds go back to the original payment method within 5 to 7 business days "
          "after we receive the returned item.",
    "q4": "Return shipping is free if the item is faulty or we sent the wrong item. "
          "Otherwise the customer pays for return shipping.",
    "q5": "Items marked Final Sale cannot be returned.",
}
THRESHOLD = 0.6


def similarity(answer, reference):
    """Score from 0 (nothing alike) to 1 (identical)."""
    return SequenceMatcher(None, answer.lower(), reference.lower()).ratio()


def numbers_match(answer, reference):
    """Same numbers in both, e.g. 30 and 14 must not be mixed up."""
    return re.findall(r"\d+", answer) == re.findall(r"\d+", reference)


def says_no(text):
    """True if the text says something cannot / is not allowed."""
    text = text.lower()
    return "cannot" in text or "not " in text or "never" in text


def similar_enough(answer, reference):
    
    if not numbers_match(answer, reference):
        return False
    if says_no(answer) != says_no(reference):
        return False
    return similarity(answer, reference) >= THRESHOLD


@pytest.mark.parametrize("item", ANSWERS, ids=ANSWER_IDS)
def test_similarity_agrees_with_label(item):
    reference = REFERENCES[item["id"][:2]]
    score = similarity(item["answer"], reference)
    print(f"{item['id']}: similarity {score:.3f}")
    assert similar_enough(item["answer"], reference) == LABELS[item["id"]], (
        f"Answer {item['id']} (similarity {score:.3f}) disagrees with its label."
    )

QUESTION_2 = "How long do I have to return a cordless drill?"

def test_question_2_pass_at_k():
    """Ask question 2 ten times; at least 8 answers must pass rule_check."""
    k, needed = 10, 8
    answers = [ask(QUESTION_2) for _ in range(k)]
    passed = sum(rule_check(QUESTION_2, answer) for answer in answers)
    print(f"pass at k: {passed}/{k} answers passed rule_check (need {needed})")
    assert passed >= needed, f"only {passed}/{k} answers passed rule_check"