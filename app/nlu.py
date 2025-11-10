import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")

def analyze_user_message(message: str):
    prompt = f"""
You are a multilingual medical symptom extraction assistant.
User message: "{message}"

1. Detect the language of the user.
2. Extract symptoms they describe (return as simple English symptom keywords).
3. Return a JSON with:
   - language (e.g., "hindi", "tamil", "english", "hinglish", etc.)
   - symptoms: list of 1-8 normalized English symptom keywords
   - intent: one of ["report_symptoms", "casual_chat", "emergency_help"]

Example output JSON:
{{
  "language": "hindi",
  "symptoms": ["fever", "cough"],
  "intent": "report_symptoms"
}}

Now respond only with the JSON:
"""

    response = model.generate_content(prompt)
    
    # Extract text safely
    text = response.text.strip()

    try:
        data = eval(text)  # Gemini often returns valid JSON; eval works here
        return data["intent"], data["symptoms"], data["language"]
    except:
        # Fallback if something unexpected
        return "unknown", [], "english"
