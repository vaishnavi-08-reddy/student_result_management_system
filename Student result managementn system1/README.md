# EduResults | Student Result Management Dashboard

A responsive **Flask + SQLite** application to manage student results and visualize academic performance.

## Features
- Add, search, edit and delete student records
- Validate subject marks (0 to 100), unique positive roll numbers and required fields
- Calculate total out of 500, percentage, grade and pass/fail (at least 35 in every subject)
- Dashboard cards for total students, passed, failed and average percentage
- Subject-wise average bar charts and pass/fail doughnut chart (CSS, no external CDN)
- Responsive layout and confirmation before deleting
- CSRF-protected forms and SQLite parameterized queries

## Stack
Python, Flask, Flask-WTF, SQLite, HTML, CSS, Jinja2.

## Local setup (Windows)
1. Download/extract the project and open the folder in VS Code.
2. Optional: **back up** your existing `students.db` and copy it into this folder to keep records.
3. Run `python -m pip install -r requirements.txt`.
4. Run `python app.py`.
5. Open http://127.0.0.1:5000/ (do not use Live Server on port 5500).

For local debugging, set `FLASK_DEBUG=1` in your terminal before starting the app. Never enable debug mode on a public server.

## Data and privacy
- The SQLite database is **excluded from Git** by `.gitignore`. Do not upload actual student data.
- The development server is intended only for local use. Before public deployment, add authentication/authorization, secure secret management, HTTPS, backups and a production WSGI server.
- A random local secret is created on startup unless `SECRET_KEY` is provided as an environment variable. For deployment, configure a stable strong `SECRET_KEY` privately.

## Project structure
- `app.py`: Flask routes, calculations, database
- `templates/index.html`: dashboard, records and add form
- `templates/edit.html`: update form
- `static/style.css`: responsive UI and charts
- `requirements.txt`: Python dependencies

## Resume description
**Student Result Management Dashboard** | Python, Flask, SQLite, HTML/CSS
Built a responsive academic dashboard with student CRUD operations, validated marks, automated grade calculations, and database-driven performance analytics. Implemented parameterized SQL queries and CSRF protection.

## Suggested screenshots
Add screenshots of the dashboard, student form and records table to a `screenshots/` folder after testing with fictional student data.
