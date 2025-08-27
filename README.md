# Collaborative Notes (Django + WebSockets)

Minimal collaborative notes editor using Django Channels and a lightweight React client.

## Tech Stack
- Backend: Django 5, Channels, SQLite
- Frontend: React + Vite

## Quick Start

### Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 0.0.0.0:4005
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Notes
This is a concise real-time example built around a single shared document room.
