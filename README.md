# Python ↔ MongoDB (PyMongo) — Quick Guide

This README explains how to set up the environment, create the `.env`, install dependencies, and **test the connection** with MongoDB using **PyMongo**.

## Prerequisites
- **Python 3.8+** installed (`python --version`).
- Access to a MongoDB cluster (Atlas or self-hosted).

---

## 1) Create the `.env` file from `.env.example`

**Linux/macOS:**
```bash
cp .env.example .env
```

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

**Windows (CMD):**
```cmd
copy .env.example .env
```

---

## 2) Edit the `.env` with your real data

Open the `.env` file and fill in the placeholders with **your MongoDB values**.

Example (using full URI):
```ini
# .env
MONGODB_URI=mongodb+srv://<username>:<password>@<cluster>.mongodb.net/<dbname>?retryWrites=true&w=majority&appName=<appName>
```

**Placeholders:**
- `<username>` → the database user
- `<password>` → the database password
- `<cluster>` → the cluster identifier (e.g., cluster0.mte9a1g)
- `<dbname>` → the main database name (can be empty)
- `<appName>` → the configured application name (optional)

> :exclamation: Tip: if your password contains special characters (`@ : / ? # & = %` etc.), either **URL-encode** it or use Python’s `quote_plus` when building the URI.

> :warning: **Important:** keep the `.env` file out of Git. Make sure `.env` is listed in your `.gitignore`.

---

## 3) Create the virtual environment

In the project root, create an environment named `env`.

**Linux/macOS:**
```bash
python -m venv env
```

**Windows:**
```powershell
python -m venv env
```

---

## 4) Activate the virtual environment

**Linux/macOS (bash/zsh):**
```bash
source env/bin/activate
```

**Windows (PowerShell):**
```powershell
.\env\Scripts\Activate
```

**Windows (CMD):**
```cmd
env\Scriptsctivate.bat
```

You’ll know it worked when you see something like:
```
(env) user@pc:~/project$
```

---

## 5) Install dependencies via `requirements.txt`

With the virtual environment **active**:
```bash
pip install -r requirements.txt
```

---

## 6) Test the connection with `connection.py`

Run:
```bash
python connection.py
```

Expected output (example):
```
Connected successfully.
Databases: ['admin', 'local', 'mydb']
```

---

## 7) Deactivate the virtual environment

When finished:
```bash
deactivate
```

---
