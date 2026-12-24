# neeraz.log
    python -m venv .venv
    .venv\Scripts\activate        # Linux/macOS: source .venv/bin/activate
    pip install -r requirements.txt
    copy .env.example .env        # Linux/macOS: cp
    uvicorn app.main:app --reload
Site: http://127.0.0.1:8000  API docs: /docs

Add your photo as `static/images/niranjan-portrait.jpg` and CV as `static/cv.pdf`.

Read letters: `sqlite3 neeraz.db "select * from letters"`

Deploy (Render): build `pip install -r requirements.txt`, start
`uvicorn app.main:app --host 0.0.0.0 --port $PORT --proxy-headers --forwarded-allow-ips='*'`.
Set DATABASE_URL to a PostgreSQL database (add psycopg), as free-tier disks are wiped on redeploy.
