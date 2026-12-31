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
## LIVE DEMO
Live Website: https://eduresults.onrender.com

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

🎥 Project Demo

Watch the complete demonstration of EduResults – Student Result Management Dashboard.

Demo Video 1

"▶️ Watch Demo Video 1" https://github.com/vaishnavi-08-reddy/student_result_management_system/blob/main/demo1.mp4

Demo Video 2

"▶️ Watch Demo Video 2" https://github.com/vaishnavi-08-reddy/student_result_management_system/blob/main/demo2.mp4


Screenshots:
Dashboard:
https://github.com/vaishnavi-08-reddy/student_result_management_system/blob/main/Student%20result%20managementn%20system1/Dahboard%20screenshot.png
Add Student:
https://github.com/vaishnavi-08-reddy/student_result_management_system/blob/main/Student%20result%20managementn%20system1/Add%20Student%20screenshot.png
Student Records View:
https://github.com/vaishnavi-08-reddy/student_result_management_system/blob/main/Student%20result%20managementn%20system1/Student%20Records%20screenshot.png

