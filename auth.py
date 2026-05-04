import sqlite3
from datetime import datetime
from functools import wraps

from flask import flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from config import ADMIN_CODE, RESEARCHER_CODE
from data import DOMAINS
from database import get_db


def current_user():
    uid = session.get('user_id')
    if not uid:
        return None
    return get_db().execute('SELECT * FROM users WHERE id = ?', (uid,)).fetchone()


def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if not session.get('user_id'):
            return redirect(url_for('login'))
        return fn(*args, **kwargs)
    return wrapper


def role_required(*roles):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not session.get('user_id'):
                return redirect(url_for('login'))
            if session.get('user_type') not in roles:
                flash('You do not have permission to access that page.', 'error')
                return redirect(url_for('dashboard'))
            return fn(*args, **kwargs)
        return wrapper
    return decorator


def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user_type = request.form.get('user_type', '')
        internal_code = request.form.get('admin_code', '')
        domain = request.form.get('domain', '').strip()
        valid_roles = {'students', 'faculty', 'industry', 'admin', 'researcher'}
        if not username or not password or user_type not in valid_roles:
            flash('Please complete all required fields.', 'error')
            return redirect(url_for('register'))
        if user_type == 'admin':
            if internal_code != ADMIN_CODE or domain not in DOMAINS:
                flash('Registration could not be completed.', 'error')
                return redirect(url_for('register'))
        elif user_type == 'researcher':
            if internal_code != RESEARCHER_CODE:
                flash('Registration could not be completed.', 'error')
                return redirect(url_for('register'))
            domain = ''
        else:
            domain = ''
        try:
            created_at = datetime.utcnow().isoformat(timespec='seconds')
            cursor = get_db().execute(
                'INSERT INTO users(username, password_hash, user_type, domain, created_at) VALUES (?, ?, ?, ?, ?)',
                (username, generate_password_hash(password), user_type, domain, created_at),
            )
            new_user_id = cursor.lastrowid
            if user_type == 'researcher':
                from notifications import get_researcher_notification_settings
                get_researcher_notification_settings(new_user_id)
            get_db().commit()
            if user_type == 'admin':
                from notifications import notify_new_admin_registered
                notify_new_admin_registered(username, domain, created_at)
            flash('Account created. Please sign in.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('That username is already in use.', 'error')
    return render_template('register.html', domains=DOMAINS)


def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user = get_db().execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        if not user or not check_password_hash(user['password_hash'], password):
            flash('Incorrect username or password.', 'error')
            return redirect(url_for('login'))
        session['user_id'] = user['id']
        session['user_type'] = user['user_type']
        session['username'] = user['username']
        return redirect(url_for('dashboard'))
    return render_template('login.html')


def logout():
    session.clear()
    return redirect(url_for('index'))


def register_auth_routes(app):
    app.add_url_rule('/register', 'register', register, methods=['GET', 'POST'])
    app.add_url_rule('/login', 'login', login, methods=['GET', 'POST'])
    app.add_url_rule('/logout', 'logout', logout)
