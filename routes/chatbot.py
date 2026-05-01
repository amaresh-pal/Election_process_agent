from flask import Blueprint, render_template, request, jsonify
from utils.file_handler import read_faqs
import os

chatbot_bp = Blueprint('chatbot', __name__)

def get_faq_answer(question):
    """Simple keyword-based FAQ matching."""
    faqs = read_faqs()
    question_lower = question.lower()
    keywords = {
        'register': 'registration', 'registration': 'registration',
        'document': 'voting', 'bring': 'voting', 'id': 'voting',
        'age': 'eligibility', 'old': 'eligibility', 'years': 'eligibility',
        'booth': 'booth', 'where': 'booth', 'location': 'booth',
        'time': 'voting', 'timing': 'voting', 'hour': 'voting',
        'move': 'registration', 'address': 'registration'
    }
    category = None
    for kw, cat in keywords.items():
        if kw in question_lower:
            category = cat
            break
    if category:
        matches = [f for f in faqs if f['category'] == category]
        if matches:
            return matches[0]['answer']
    return "I'm sorry, I couldn't find a specific answer. Please contact your local election office or check the official ECI website at eci.gov.in"

@chatbot_bp.route('/')
def chat_page():
    return render_template('chatbot.html')

@chatbot_bp.route('/api/message', methods=['POST'])
def message():
    data = request.get_json()
    user_message = data.get('message', '').strip()
    if not user_message:
        return jsonify({"response": "Please ask me something!"})

    # Try to use Gemini API if key is available
    api_key = os.environ.get('GEMINI_API_KEY', '')
    if api_key:
        try:
            import google.generativeai as genai
            faqs = read_faqs()
            faq_context = "\n".join([f"Q: {f['question']}\nA: {f['answer']}" for f in faqs])
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel(
                model_name="models/gemini-2.0-flash",
                system_instruction=f"You are an election assistant for Indian elections. Answer voter questions helpfully and concisely. Use this FAQ knowledge:\n{faq_context}"
            )
            response = model.generate_content(user_message)
            reply = response.text
        except Exception as e:
            print("Gemini API Error:", e)
            reply = get_faq_answer(user_message)
    else:
        reply = get_faq_answer(user_message)

    return jsonify({"response": reply})
