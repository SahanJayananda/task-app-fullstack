# Task API

A simple CRUD REST API for managing tasks, built with FastAPI and SQLAlchemy.

## Project Structure

This project keeps the backend and frontend in one GitHub-ready root folder:

```text
task-app-fullstack/
	backend/
		main.py
		requirements.txt
		database1.py
		db_test.py
		app.db
	frontend/
		index.html
		script.js
		style.css
	README.md
	.gitignore
```

## Features
- Create, read, update, and delete tasks
- Data stored in a SQLite database
- Automatic interactive docs at /docs

## Tech
Python, FastAPI, SQLAlchemy, SQLite

## Run it
cd backend
pip install -r requirements.txt
..\.venv\Scripts\python.exe -m fastapi dev main.py

Open `frontend/index.html` in your browser for the frontend.