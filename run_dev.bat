@echo off
call conda activate rasa310
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
