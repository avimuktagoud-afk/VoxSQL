@echo off
python -m pip install -r requirements.txt
start cmd /k python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
streamlit run app.py
