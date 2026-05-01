import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from routes.chatbot import get_faq_answer

def test_age_question():
    answer = get_faq_answer("What is the minimum age to vote?")
    assert "18" in answer

def test_document_question():
    answer = get_faq_answer("What documents should I bring?")
    assert len(answer) > 0

def test_unknown_question():
    answer = get_faq_answer("xyzabcunknownquestion")
    assert "eci.gov.in" in answer or "contact" in answer.lower()

if __name__ == '__main__':
    test_age_question()
    test_document_question()
    test_unknown_question()
    print("All chatbot tests passed!")
