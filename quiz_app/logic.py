import random
from .db import Session
from .models import Question, Answer

def add_question_to_db(question_text, answers_with_flags):
    """Fügt eine neue Frage mit Antworten hinzu.
    answers_with_flags = [(text, is_correct), ...]"""
    session = Session()
    question = Question(text=question_text)
    session.add(question)
    session.commit()

    for text, is_correct in answers_with_flags:
        ans = Answer(text=text, is_correct=is_correct, question_id=question.id)
        session.add(ans)
    session.commit()
    session.close()

def get_random_question():
    """Gibt eine zufällige Frage zurück (Text, Antworten, Index der richtigen)."""
    session = Session()
    questions = session.query(Question).all()
    if not questions:
        session.close()
        return None
    q = random.choice(questions)
    answers = [a.text for a in q.answers]
    correct_index = next(i for i, a in enumerate(q.answers) if a.is_correct)
    session.close()
    return q.text, answers, correct_index
