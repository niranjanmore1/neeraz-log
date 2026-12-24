import os
from datetime import datetime, timezone
from dotenv import load_dotenv
from sqlalchemy import create_engine, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, sessionmaker

load_dotenv()
URL = os.getenv("DATABASE_URL", "sqlite:///./neeraz.db")
engine = create_engine(URL, pool_pre_ping=True,
    connect_args={"check_same_thread": False} if URL.startswith("sqlite") else {})
Session = sessionmaker(engine, expire_on_commit=False)
now = lambda: datetime.now(timezone.utc)

class Base(DeclarativeBase): pass

class Project(Base):
    __tablename__ = "projects"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(120))
    stamp: Mapped[str] = mapped_column(String(20))
    stack: Mapped[str] = mapped_column(Text)
    summary: Mapped[str] = mapped_column(Text)
    url: Mapped[str] = mapped_column(String(200))

class Letter(Base):
    __tablename__ = "letters"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    email: Mapped[str] = mapped_column(String(120))
    message: Mapped[str] = mapped_column(Text)
    created: Mapped[datetime] = mapped_column(default=now)

class Note(Base):
    __tablename__ = "guestbook"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80))
    message: Mapped[str] = mapped_column(String(300))
    created: Mapped[datetime] = mapped_column(default=now)

GH = "https://github.com/niranjanmore1"
SEED = [
 ("GreenGuard AI: HPC Monitoring & Failure Prediction","IN PROGRESS","Linux, Slurm, OpenMPI, Prometheus, Grafana, AWS S3, LightGBM","Multi-node HPC telemetry and job failure prediction (94.80% accuracy, 89.91% Macro F1) with AWS S3 state archival.",GH),
 ("api-rate-limiter","SYSTEMS","Token Bucket, Sliding Window, HTTP 429, Retry-After","Low-latency request throttling that protects APIs from traffic spikes and abuse.",GH+"/api-rate-limiter"),
 ("hcp-dns-simulator","NETWORKING","DNS, A/CNAME/MX, Root to TLD to Authoritative, TTL caching","Interactive simulator tracing recursive and iterative DNS lookups and caching.",GH+"/hcp-dns-simulator"),
 ("Resume.ai","COMPLETED","Python, Flask, React, GitHub Actions, Vercel, Render","ATS-aligned resume builder with automated multi-cloud CI/CD.",GH),
 ("Smart Job Searching Portal","COMPLETED","TypeScript, PHP, HTML, CSS, JavaScript, SQL","Career tracking with secure auth, an AI job recommendation chatbot and an upskilling hub.",GH),
 ("Predictive ML & BI Suite","COMPLETED","Python, Keras, Pandas, NumPy, Matplotlib, Power BI","Animal classifier CNN, house price regression, spam classifier, Blinkit and Adidas dashboards.",GH),
 ("Additional Builds","COMPLETED","Core Java, MongoDB, Figma, HTML, CSS, JavaScript","Library and Hotel Management CLI, and a responsive Tesla web clone.",GH),
]

def init_db():
    Base.metadata.create_all(engine)
    with Session.begin() as s:
        if not s.query(Project).first():
            s.add_all(Project(**dict(zip(("title","stamp","stack","summary","url"), p))) for p in SEED)
