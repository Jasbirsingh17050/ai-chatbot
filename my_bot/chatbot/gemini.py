import google.generativeai as genai
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

print("Gemini model loading...")

model = genai.GenerativeModel("models/gemini-2.5-flash")

def generate_text(prompt):

    response = model.generate_content(prompt)

    return response.text