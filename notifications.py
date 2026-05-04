import os
import smtplib
from datetime import datetime
from email.message import EmailMessage

from config import (
    MAIL_DEFAULT_RECIPIENT,
    MAIL_DEFAULT_SENDER,
    MAIL_PORT,
    MAIL_SERVER,
    MAIL_USE_TLS,
)
from database import get_db


def _truthy(value):
    return str(value).strip().lower() in {'1', 'true', 'yes', 'on'}


def get_researcher_notification_settings(user_id):
    db = get_db()
    row = db.execute(
        'SELECT * FROM researcher_notification_settings WHERE user_id = ?',
        (user_id,),
    ).fetchone()
    if row:
        return row
    now = datetime.utcnow().isoformat(timespec='seconds')
    db.execute(
        '''
        INSERT INTO researcher_notification_settings
        (user_id, sender_email, recipient_email, smtp_app_password, admin_signup_enabled, created_at, updated_at)
        VALUES (?, ?, ?, '', 1, ?, ?)
        ''',
        (user_id, MAIL_DEFAULT_SENDER, MAIL_DEFAULT_RECIPIENT, now, now),
    )
    db.commit()
    return db.execute(
        'SELECT * FROM researcher_notification_settings WHERE user_id = ?',
        (user_id,),
    ).fetchone()


def save_researcher_notification_settings(user_id, sender_email, recipient_email, enabled, smtp_app_password=None):
    current = get_researcher_notification_settings(user_id)
    password_to_store = current['smtp_app_password'] or ''
    if smtp_app_password is not None and smtp_app_password.strip():
        password_to_store = smtp_app_password.strip()
    now = datetime.utcnow().isoformat(timespec='seconds')
    get_db().execute(
        '''
        UPDATE researcher_notification_settings
        SET sender_email = ?, recipient_email = ?, smtp_app_password = ?, admin_signup_enabled = ?, updated_at = ?
        WHERE user_id = ?
        ''',
        (sender_email, recipient_email, password_to_store, 1 if enabled else 0, now, user_id),
    )
    get_db().commit()


def clear_researcher_app_password(user_id):
    now = datetime.utcnow().isoformat(timespec='seconds')
    get_db().execute(
        '''
        UPDATE researcher_notification_settings
        SET smtp_app_password = '', updated_at = ?
        WHERE user_id = ?
        ''',
        (now, user_id),
    )
    get_db().commit()


def _smtp_config(sender_email, stored_app_password=''):
    server = os.environ.get('MAIL_SERVER', MAIL_SERVER)
    port = int(os.environ.get('MAIL_PORT', MAIL_PORT))
    use_tls = _truthy(os.environ.get('MAIL_USE_TLS', str(MAIL_USE_TLS)))
    username = os.environ.get('MAIL_USERNAME', sender_email)
    password = os.environ.get('MAIL_PASSWORD') or stored_app_password or ''
    return server, port, use_tls, username, password


def send_email_notification(sender_email, recipient_email, subject, body, stored_app_password=''):
    server, port, use_tls, username, password = _smtp_config(sender_email, stored_app_password)

    message = EmailMessage()
    message['From'] = sender_email
    message['To'] = recipient_email
    message['Subject'] = subject
    message.set_content(body)

    if not password:
        print('\n[Email notification skipped: app password is not set]')
        print(f'From: {sender_email}')
        print(f'To: {recipient_email}')
        print(f'Subject: {subject}')
        print(body)
        print('[/Email notification skipped]\n')
        return False, 'App password is not set. The notification was printed in the terminal instead.'

    try:
        with smtplib.SMTP(server, port, timeout=20) as smtp:
            if use_tls:
                smtp.starttls()
            smtp.login(username, password)
            smtp.send_message(message)
        return True, 'Email notification sent.'
    except Exception as exc:
        print('\n[Email notification failed]')
        print(f'From: {sender_email}')
        print(f'To: {recipient_email}')
        print(f'Subject: {subject}')
        print(str(exc))
        print('[/Email notification failed]\n')
        return False, str(exc)


def notify_new_admin_registered(admin_username, admin_domain, registered_at):
    db = get_db()
    researchers = db.execute(
        '''
        SELECT u.id, u.username,
               COALESCE(s.sender_email, ?) AS sender_email,
               COALESCE(s.recipient_email, ?) AS recipient_email,
               COALESCE(s.smtp_app_password, '') AS smtp_app_password,
               COALESCE(s.admin_signup_enabled, 1) AS admin_signup_enabled
        FROM users u
        LEFT JOIN researcher_notification_settings s ON s.user_id = u.id
        WHERE u.user_type = 'researcher'
        ''',
        (MAIL_DEFAULT_SENDER, MAIL_DEFAULT_RECIPIENT),
    ).fetchall()

    subject = 'New course coordinator registered on FutureYOU IQ'
    body = (
        'A new course coordinator has registered on the FutureYOU IQ platform.\n\n'
        f'Username: {admin_username}\n'
        f'Domain: {admin_domain or "Unspecified"}\n'
        f'Registered at: {registered_at}\n\n'
        'Please log in to the researcher dashboard to review platform activity.'
    )

    results = []
    for researcher in researchers:
        if not researcher['admin_signup_enabled']:
            continue
        result = send_email_notification(
            researcher['sender_email'],
            researcher['recipient_email'],
            subject,
            body,
            researcher['smtp_app_password'] or '',
        )
        results.append(result)
    return results
