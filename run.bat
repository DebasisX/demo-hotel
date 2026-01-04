@echo off

echo Starting MongoDB...
net start MongoDB

echo Starting Backend...
start cmd /k "cd backend && venv\Scripts\activate && python app.py"

echo Starting Frontend...
start cmd /k "cd frontend && npm start"


