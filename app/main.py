import os, time, smtplib
from contextlib import asynccontextmanager
from email.message import EmailMessage
from pathlib import Path
import httpx
from fastapi import FastAPI, Request, HTTPException, BackgroundTasks
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import select
from .db import Session, Project, Letter, Note, init_db

@asynccontextmanager
async def lifespan(_):
    init_db()
    yield

app = FastAPI(title="neeraz.log API", lifespan=lifespan)

class Clean(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

class LetterIn(Clean):
    name: str = Field(min_length=2, max_length=80)
    email: str = Field(max_length=120, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    message: str = Field(min_length=10, max_length=2000)

class NoteIn(Clean):
    name: str = Field(min_length=2, max_length=80)
    message: str = Field(min_length=3, max_length=300)

class Ask(Clean):
    question: str = Field(min_length=2, max_length=300)

hits: dict[str, list[float]] = {}
def limit(req: Request, kind: str, n=5, window=600):
    key, t = f"{kind}:{req.client.host}", time.time()
    recent = [x for x in hits.get(key, []) if t - x < window]
    if len(recent) >= n:
        raise HTTPException(429, "Too many requests. Try again later.", {"Retry-After": str(window)})
    hits[key] = recent + [t]

def row(o, *f): return {k: getattr(o, k) for k in f}

@app.get("/api/projects")
def projects():
    with Session() as s:
        return [row(p, "id","title","stamp","stack","summary","url") for p in s.scalars(select(Project).order_by(Project.id))]

def mail(d: LetterIn):
    user, pw = os.getenv("SMTP_USER"), os.getenv("SMTP_PASSWORD")
    if not (user and pw): return
    m = EmailMessage()
    m["Subject"], m["From"], m["To"], m["Reply-To"] = "New letter on neeraz.log", user, user, d.email
    m.set_content(f"{d.name} <{d.email}>\n\n{d.message}")
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=20) as smtp:
        smtp.starttls(); smtp.login(user, pw); smtp.send_message(m)

@app.post("/api/contact", status_code=201)
def contact(d: LetterIn, req: Request, bg: BackgroundTasks):
    limit(req, "contact")
    with Session.begin() as s:
        l = Letter(**d.model_dump()); s.add(l)
    bg.add_task(mail, d)
    return {"status": "DISPATCH RECEIVED", "receipt": l.id}

@app.get("/api/guestbook")
def notes():
    with Session() as s:
        return [row(n, "name","message","created") for n in s.scalars(select(Note).order_by(Note.id.desc()).limit(20))]

@app.post("/api/guestbook", status_code=201)
def add_note(d: NoteIn, req: Request):
    limit(req, "note")
    with Session.begin() as s: s.add(Note(**d.model_dump()))
    return {"ok": True}

cache = {"at": 0.0, "data": {"repos": [], "commits": []}}
@app.get("/api/github")
def github():
    if time.time() - cache["at"] < 600: return cache["data"]
    cache["at"] = time.time()
    tok = os.getenv("GITHUB_TOKEN")
    try:
        with httpx.Client(base_url="https://api.github.com", timeout=8, headers={"Authorization": f"Bearer {tok}"} if tok else {}) as c:
            r = c.get("/users/niranjanmore1/repos", params={"sort": "pushed", "per_page": 6}); r.raise_for_status()
            repos = [{"name": x["name"], "stars": x["stargazers_count"], "language": x["language"], "url": x["html_url"]} for x in r.json()]
            commits = []
            for x in repos[:3]:
                q = c.get(f"/repos/niranjanmore1/{x['name']}/commits", params={"per_page": 1})
                if q.is_success and q.json():
                    commits.append(f"{x['name']}: {q.json()[0]['commit']['message'].splitlines()[0]}")
        cache["data"] = {"repos": repos, "commits": commits}
    except httpx.HTTPError:
        pass  # keep the last good copy
    return cache["data"]

FAQ = {
 ("hpc","slurm","cluster"): "HPC stack: Linux, Slurm, OpenMPI, Prometheus and Grafana. He is doing PGCP-HPCSA at C-DAC ACTS Pune.",
 ("project","built"): "Highlights: GreenGuard AI, api-rate-limiter, hcp-dns-simulator and Resume.ai.",
 ("intern","experience","work"): "ML Engineer Intern at Utah Tech Labs (2025-26) and Backend Developer Intern at Bluestock Fintech (2025).",
 ("available","hire","contact"): "Send a Letter to the Editor below or email niranjanmore748@gmail.com.",
}
@app.post("/api/chat")
def chat(d: Ask, req: Request):
    limit(req, "chat", 30)
    q = d.question.lower()
    return {"answer": next((a for keys, a in FAQ.items() if any(k in q for k in keys)), "Ask about HPC, projects, internships or availability.")}

app.mount("/", StaticFiles(directory=Path(__file__).parent.parent / "static", html=True), name="site")


def mail(d: LetterIn):
    r = httpx.post("https://api.resend.com/emails", timeout=15,
        headers={"Authorization": f"Bearer {os.getenv('RESEND_API_KEY')}"},
        json={"from": "neeraz.log <onboarding@resend.dev>", "to": ["niranjanmore748@gmail.com"],
              "reply_to": d.email, "subject": "New letter on neeraz.log",
              "text": f"{d.name} <{d.email}>\n\n{d.message}"})
    r.raise_for_status()
