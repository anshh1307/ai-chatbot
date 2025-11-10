from fastapi import FastAPI
from app.nlu import analyze_user_message
from app.decision_engine import diagnose
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from app.localization import translate_response  # we will add this next


app = FastAPI()
load_dotenv()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def home():
    return {"message": "✅ AI Public Health Chatbot Backend Running"}

@app.post("/chat")
def chat(message: str):
    intent, symptoms = analyze_user_message(message)
    result = diagnose(intent, symptoms)
    return {
        "intent": intent,
        "symptoms": symptoms,
        "response": result
    }



@app.post("/chat")
def chat(message: str):
    intent, symptoms, lang = analyze_user_message(message)
    result = diagnose(intent, symptoms)
    response = translate_response(result, lang)
    return response
