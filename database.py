import sqlite3
from datetime import datetime
from flask import g

from config import DB_PATH, MAIL_DEFAULT_RECIPIENT, MAIL_DEFAULT_SENDER
from data import COURSES

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(exc):
    db = g.pop('db', None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DB_PATH)
    cur = db.cursor()
    cur.executescript(
        '''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            user_type TEXT NOT NULL,
            domain TEXT DEFAULT '',
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS courses (
            code TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT DEFAULT '',
            created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_code TEXT NOT NULL,
            subject_code TEXT NOT NULL,
            subject_name TEXT NOT NULL,
            year_level INTEGER NOT NULL,
            UNIQUE(course_code, subject_code)
        );
        CREATE TABLE IF NOT EXISTS employability_surveys (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            respondent_type TEXT NOT NULL,
            course_code TEXT NOT NULL,
            demographics_json TEXT NOT NULL,
            responses_json TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS subject_mappings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            course_code TEXT NOT NULL,
            subject_code TEXT NOT NULL,
            year_level TEXT NOT NULL,
            responses_json TEXT NOT NULL,
            scores_json TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS student_checklists (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            course_code TEXT NOT NULL,
            year_level TEXT NOT NULL,
            responses_json TEXT NOT NULL,
            scores_json TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS researcher_notification_settings (
            user_id INTEGER PRIMARY KEY,
            sender_email TEXT NOT NULL,
            recipient_email TEXT NOT NULL,
            smtp_app_password TEXT DEFAULT '',
            admin_signup_enabled INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
        '''
    )
    existing_user_columns = [row[1] for row in cur.execute('PRAGMA table_info(users)').fetchall()]
    if 'domain' not in existing_user_columns:
        cur.execute("ALTER TABLE users ADD COLUMN domain TEXT DEFAULT ''")

    existing_course_columns = [row[1] for row in cur.execute('PRAGMA table_info(courses)').fetchall()]
    if 'description' not in existing_course_columns:
        cur.execute("ALTER TABLE courses ADD COLUMN description TEXT DEFAULT ''")
    if 'created_at' not in existing_course_columns:
        cur.execute('ALTER TABLE courses ADD COLUMN created_at TEXT')

    existing_notification_columns = [row[1] for row in cur.execute('PRAGMA table_info(researcher_notification_settings)').fetchall()]
    if 'smtp_app_password' not in existing_notification_columns:
        cur.execute("ALTER TABLE researcher_notification_settings ADD COLUMN smtp_app_password TEXT DEFAULT ''")

    seed_time = datetime.utcnow().isoformat(timespec='seconds')
    researcher_rows = cur.execute("SELECT id FROM users WHERE user_type = 'researcher'").fetchall()
    for row in researcher_rows:
        cur.execute(
            '''
            INSERT OR IGNORE INTO researcher_notification_settings
            (user_id, sender_email, recipient_email, admin_signup_enabled, created_at, updated_at)
            VALUES (?, ?, ?, 1, ?, ?)
            ''',
            (row[0], MAIL_DEFAULT_SENDER, MAIL_DEFAULT_RECIPIENT, seed_time, seed_time),
        )

    for course in COURSES:
        cur.execute(
            'INSERT OR IGNORE INTO courses(code, name, description, created_at) VALUES (?, ?, ?, ?)',
            (course['code'], course['name'], course.get('description', ''), seed_time),
        )
        for subject_code, subject_name, year_level in course['subjects']:
            cur.execute(
                'INSERT OR IGNORE INTO subjects(course_code, subject_code, subject_name, year_level) VALUES (?, ?, ?, ?)',
                (course['code'], subject_code, subject_name, year_level),
            )
    db.commit()
    db.close()
