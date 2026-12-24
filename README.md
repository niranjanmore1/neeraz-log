```console
niranjan@neeraz:~$ cat /etc/motd

                              _
 _ __   ___  ___ _ __ __ _ ___| | ___   __ _
| '_ \ / _ \/ _ \ '__/ _` |_  / |/ _ \ / _` |
| | | |  __/  __/ | | (_| |/ /| | (_) | (_| |
|_| |_|\___|\___|_|  \__,_/___|_|\___/ \__, |
                                       |___/
The Engineering & Infrastructure Chronicle of Niranjan More
```

**`$ xdg-open`** → [neeraz-log.onrender.com](https://neeraz-log.onrender.com/) *(free hosting, first load can take about a minute)*

## `$ whoami`

```console
AI/ML Engineer | HPC Infrastructure Specialist
```

## `$ ls -1 features/`

```console
front_page/       # headline, portrait, CV
dispatches/       # project cards
from_the_wire/    # live GitHub activity
career_log/       # internships and education
letters/          # contact form with email
guestbook/        # public endorsements
ask_the_desk/     # keyword-based answers
midnight_mode/    # dark theme
```

## `$ cat stack.conf`

```ini
backend  = FastAPI, SQLAlchemy
database = SQLite / PostgreSQL
frontend = HTML, CSS, JavaScript
mail     = Resend
hosting  = Render
```

## `$ ./install.sh`

```bash
git clone https://github.com/niranjanmore1/neeraz-log.git
cd neeraz-log
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
echo "RESEND_API_KEY=your_key" >> .env
uvicorn app.main:app --reload
```

## `$ curl localhost:8000/api`

```console
GET        /api/projects     list projects
GET        /api/github       repos and commits
POST       /api/contact      send a letter
GET POST   /api/guestbook    read or add notes
POST       /api/chat         ask a question
```
## `$ systemctl status neeraz.log`

**Live at:** https://neeraz-log.onrender.com/

*Free hosting, so the first load can take about a minute.*

## `$ finger niranjan`

[GitHub](https://github.com/niranjanmore1) · [LinkedIn](https://linkedin.com/in/niranjansmore) · [Email](mailto:niranjanmore748@gmail.com)






```console
niranjan@neeraz:~$ exit
logout
```
