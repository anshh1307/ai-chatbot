# Project Setup (Quick Reference)

## 1) Python Version
Use **Python 3.10.x** only.

Check Python:
python --version

If not 3.10, install:
https://www.python.org/downloads/release/python-3100/


## 2) Create and Activate Virtual Environment
cd backend
python -m venv venv

### Windows:
venv\Scripts\activate

### Mac / Linux:
source venv/bin/activate


## 3) Install Required Python Libraries
pip install -r requirements.txt

If pip outdated:
python -m pip install --upgrade pip


## 4) Gemini API Setup
Get API Key:
https://aistudio.google.com/app/apikey

Create .env in backend/:
GEMINI_API_KEY=YOUR_KEY_HERE


## 5) Run Backend
uvicorn app.main:app --reload
(Backend opens at http://127.0.0.1:8000/docs)



------------------------------------------------------------

# FRONTEND (Next.js Web App)

## 1) Install Node.js (if not installed)
Download:
https://nodejs.org/en/download/

Check:
node -v
npm -v


## 2) Install Dependencies (Only first time)
cd frontend
npm install

## 3) Run Frontend
npm run dev
(Frontend opens at http://localhost:3000)
