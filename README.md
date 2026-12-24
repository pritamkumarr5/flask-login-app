# Flask Login App

A simple signup and login project using Python, Flask and SQLite.

## Features

- Sign up with name, email and password
- Log in with email and password
- Dashboard that only logged-in users can open
- Passwords stored as hashes, never as plain text

## Project structure

```
flask-login-app/
├── app.py             routes and login logic
├── db.py              all database queries
├── requirements.txt   packages to install
├── templates/         HTML pages
└── static/style.css   styling
```

## Run locally

Windows:

```
python -m venv venv
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python app.py
```

Mac or Linux:

```
python3 -m venv venv
venv/bin/python -m pip install -r requirements.txt
venv/bin/python app.py
```

Open http://127.0.0.1:5000

The database file `users.db` is created automatically on the first run.

## Database

Table `users`:

| Column        | Type    | Rule                    |
|---------------|---------|-------------------------|
| id            | INTEGER | primary key, automatic  |
| name          | TEXT    | required                |
| email         | TEXT    | required, unique        |
| password_hash | TEXT    | required                |
| created_at    | TEXT    | set automatically (UTC) |

## Deploy

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Environment variable: `SECRET_KEY` set to a long random value
