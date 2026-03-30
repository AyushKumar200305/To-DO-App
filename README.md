# My ToDo App

A clean, minimal task manager built with **Flask** + **SQLite**.

## Features
- Add, edit, delete tasks
- Timestamps on every task
- Dark-mode UI

## Run Locally

```bash
pip install -r requirements.txt
python app.py
```

Visit `http://localhost:5000`

## Deploy (Render / Railway / Fly.io)

Set environment variable:
```
SECRET_KEY=your-random-secret-key
```

Start command: `gunicorn app:app`
