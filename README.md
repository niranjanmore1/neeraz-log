# neeraz.log

A vintage broadsheet-style portfolio for Niranjan More, AI/ML Engineer and HPC Infrastructure Specialist.

## Features

- Newspaper layout with a light and "Midnight Edition" dark theme
- Project cards served from a database
- Live GitHub repositories and recent commits
- Contact form that saves each letter and emails it through Resend
- Guestbook and a keyword-based "Ask the Desk" box
- Rate limiting on the form endpoints

## Tech stack

FastAPI, SQLAlchemy, SQLite (or PostgreSQL), HTML, CSS and JavaScript.

## Run locally (Windows)

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python -m uvicorn app.main:app --reload
```

On Linux or macOS, use `source .venv/bin/activate` and `cp`.

- Site: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs

## Environment variables

| Name | Purpose |
|---|---|
| `RESEND_API_KEY` | Sends contact-form email |
| `DATABASE_URL` | Optional. Defaults to `sqlite:///./neeraz.db` |
| `GITHUB_TOKEN` | Optional. Raises the GitHub API rate limit |

Never commit `.env`.

## API

| Method | Path | Description |
|---|---|---|
| GET | `/api/projects` | List projects |
| GET | `/api/github` | Repositories and commits (cached for 10 minutes) |
| POST | `/api/contact` | Send a letter |
| GET, POST | `/api/guestbook` | Read or add notes |
| POST | `/api/chat` | Ask a question |

## Project structure

```
app/main.py     API routes and email
app/db.py       Database models and seed data
static/         Page, styles, script, photo and CV
```

## Deploy on Render

- Build: `pip install -r requirements.txt`
- Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT --proxy-headers --forwarded-allow-ips='*'`
- Add `RESEND_API_KEY` under Environment Variables

The free plan wipes SQLite data on restarts and redeploys. For permanent data, set `DATABASE_URL` to a PostgreSQL address starting with `postgresql+psycopg://` and add `psycopg[binary]` to `requirements.txt`.
