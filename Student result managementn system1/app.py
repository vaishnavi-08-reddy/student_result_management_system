from pathlib import Path
import sqlite3
import os
import secrets
from flask_wtf.csrf import CSRFProtect
from flask import Flask, render_template, request, redirect, url_for, flash, abort

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY') or secrets.token_hex(32)
CSRFProtect(app)
DB = Path(__file__).resolve().parent / 'students.db'
SUBJECTS = ('python', 'java', 'maths', 'english', 'dbms')
BRANCHES = ('CSE', 'ECE', 'EEE', 'IT', 'MECH', 'CIVIL')
SECTIONS = ('A', 'B', 'C', 'D')

def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with connect() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS students (
          roll_number INTEGER PRIMARY KEY, name TEXT NOT NULL, branch TEXT NOT NULL,
          section TEXT NOT NULL, python INTEGER NOT NULL, java INTEGER NOT NULL,
          maths INTEGER NOT NULL, english INTEGER NOT NULL, dbms INTEGER NOT NULL,
          total INTEGER NOT NULL, percentage REAL NOT NULL, grade TEXT NOT NULL,
          status TEXT NOT NULL)''')

def parse_form(include_roll=True):
    data = {}
    if include_roll:
        data['roll_number'] = int(request.form['roll_number'])
        if data['roll_number'] <= 0:
            raise ValueError('Roll number must be positive.')
    data['name'] = request.form['name'].strip()
    data['branch'] = request.form['branch']
    data['section'] = request.form['section']
    if not data['name'] or len(data['name']) > 120:
        raise ValueError('Enter a name (maximum 120 characters).')
    if data['branch'] not in BRANCHES or data['section'] not in SECTIONS:
        raise ValueError('Choose a valid branch and section.')
    for subject in SUBJECTS:
        data[subject] = int(request.form[subject])
        if not 0 <= data[subject] <= 100:
            raise ValueError('Marks must be between 0 and 100.')
    data['total'] = sum(data[s] for s in SUBJECTS)
    data['percentage'] = data['total'] / 5
    p = data['percentage']
    data['grade'] = 'A+' if p >= 90 else 'A' if p >= 80 else 'B' if p >= 70 else 'C' if p >= 60 else 'D' if p >= 50 else 'F'
    data['status'] = 'Pass' if all(data[s] >= 35 for s in SUBJECTS) else 'Fail'
    return data

@app.get('/')
def index():
    query = request.args.get('search', '').strip()
    with connect() as db:
        if query:
            students = db.execute('SELECT * FROM students WHERE CAST(roll_number AS TEXT) LIKE ? OR name LIKE ? ORDER BY roll_number', (f'%{query}%', f'%{query}%')).fetchall()
        else:
            students = db.execute('SELECT * FROM students ORDER BY roll_number').fetchall()
        stats = db.execute('''SELECT COUNT(*) AS total, COALESCE(SUM(CASE WHEN status='Pass' THEN 1 ELSE 0 END),0) AS passed,
            COALESCE(AVG(percentage),0) AS average, AVG(python) AS python, AVG(java) AS java,
            AVG(maths) AS maths, AVG(english) AS english, AVG(dbms) AS dbms FROM students''').fetchone()
    total = stats['total']
    return render_template('index.html', students=students, query=query, stats=stats,
        failed=total-stats['passed'], pass_rate=round(stats['passed']*100/total, 1) if total else 0,
        subjects=SUBJECTS, branches=BRANCHES, sections=SECTIONS)

@app.post('/add')
def add_student():
    try:
        data = parse_form()
        with connect() as db:
            columns = ','.join(data)
            placeholders = ','.join('?' for _ in data)
            db.execute(f'INSERT INTO students ({columns}) VALUES ({placeholders})', tuple(data.values()))
        flash('Student added successfully.', 'success')
    except (ValueError, KeyError) as exc:
        flash(f'Invalid student details: {exc}', 'error')
    except sqlite3.IntegrityError:
        flash('That roll number already exists.', 'error')
    return redirect(url_for('index'))

@app.get('/search')
def search_student():
    return redirect(url_for('index', search=request.args.get('search', '')))

@app.get('/edit/<int:roll_number>')
def edit_student(roll_number):
    with connect() as db:
        student = db.execute('SELECT * FROM students WHERE roll_number=?', (roll_number,)).fetchone()
    if student is None:
        abort(404)
    return render_template('edit.html', student=student, subjects=SUBJECTS, branches=BRANCHES, sections=SECTIONS)

@app.post('/update/<int:roll_number>')
def update_student(roll_number):
    try:
        data = parse_form(include_roll=False)
        with connect() as db:
            result = db.execute('UPDATE students SET ' + ', '.join(f'{key}=?' for key in data) + ' WHERE roll_number=?', (*data.values(), roll_number))
        if result.rowcount == 0:
            abort(404)
        flash('Student updated successfully.', 'success')
        return redirect(url_for('index'))
    except (ValueError, KeyError) as exc:
        flash(f'Invalid student details: {exc}', 'error')
        return redirect(url_for('edit_student', roll_number=roll_number))

@app.post('/delete/<int:roll_number>')
def delete_student(roll_number):
    with connect() as db:
        db.execute('DELETE FROM students WHERE roll_number=?', (roll_number,))
    flash('Student deleted.', 'success')
    return redirect(url_for('index'))

init_db()
if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG') == '1', host='127.0.0.1', port=5000)
