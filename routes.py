import json
import re
import sqlite3
from datetime import datetime

from flask import flash, redirect, render_template, request, session, url_for

from auth import current_user, login_required, role_required
from data import (
    SUBJECT_MAPPING_INTRO, STUDENT_CHECKLIST_INTRO,
    INDUSTRY_AWARENESS, SELF_AWARENESS, PRACTICAL_EXPERIENCE, OBSERVED_SIGNALS,
    SURVEY_CONFIGS, LIKERT_OPTIONS, YEAR_OPTIONS, FORM_STATUS_OPTIONS,
)
from database import get_db
from notifications import get_researcher_notification_settings, save_researcher_notification_settings, clear_researcher_app_password
from exports import export_text_for_submission, make_pdf, make_png, build_visual_export_spec, render_visual_to_png, render_visual_to_pdf
from services import build_mapping_payload, build_survey_sections, admin_dashboard_data, get_submission_row, aggregate_heatmap, build_infographic_data, section_mean_for_submission
from utils import course_catalog, course_choices, subject_choices, course_name_from_code, format_likert, mapping_submission_sections

def index():
    return render_template('index.html')


def inject_nav():
    return {'current_user': current_user(), 'course_choices': course_choices()}


def dashboard():
    user = current_user()
    db = get_db()
    context = {'user': user}
    if user['user_type'] == 'students':
        survey = db.execute("SELECT * FROM employability_surveys WHERE user_id = ? AND respondent_type = 'students' ORDER BY id DESC LIMIT 1", (user['id'],)).fetchone()
        checklist = db.execute('SELECT * FROM student_checklists WHERE user_id = ? ORDER BY id DESC LIMIT 1', (user['id'],)).fetchone()
        context.update({'survey': survey, 'checklist': checklist})
        return render_template('dashboard_student.html', **context)
    if user['user_type'] == 'faculty':
        survey = db.execute("SELECT * FROM employability_surveys WHERE user_id = ? AND respondent_type = 'faculty' ORDER BY id DESC LIMIT 1", (user['id'],)).fetchone()
        mapping = db.execute('SELECT * FROM subject_mappings WHERE user_id = ? ORDER BY id DESC LIMIT 1', (user['id'],)).fetchone()
        context.update({'survey': survey, 'mapping': mapping})
        return render_template('dashboard_faculty.html', **context)
    if user['user_type'] == 'industry':
        survey = db.execute("SELECT * FROM employability_surveys WHERE user_id = ? AND respondent_type = 'industry' ORDER BY id DESC LIMIT 1", (user['id'],)).fetchone()
        context.update({'survey': survey})
        return render_template('dashboard_industry.html', **context)
    context.update(admin_dashboard_data())
    context['is_researcher'] = user['user_type'] == 'researcher'
    return render_template('dashboard_admin.html', **context)


def take_survey(respondent_type):
    user = current_user()
    allowed = {'students': 'students', 'faculty': 'faculty', 'industry': 'industry'}
    if respondent_type not in allowed or user['user_type'] != allowed[respondent_type]:
        flash('You do not have access to that survey.', 'error')
        return redirect(url_for('dashboard'))
    config = SURVEY_CONFIGS[respondent_type]
    sections = build_survey_sections(respondent_type)
    if request.method == 'POST':
        if request.form.get('consent') != 'Yes':
            flash('You selected not to continue with the survey.', 'error')
            return redirect(url_for('dashboard'))
        course_code = request.form.get('course_code', '').strip()
        demographics = {field['name']: request.form.get(field['name'], '').strip() for field in config['demographics']}
        responses = {str(i): request.form.get(f'item_{i}', '') for i in range(1, 55)}
        get_db().execute(
            'INSERT INTO employability_surveys(user_id, respondent_type, course_code, demographics_json, responses_json, created_at) VALUES (?, ?, ?, ?, ?, ?)',
            (user['id'], respondent_type, course_code, json.dumps(demographics), json.dumps(responses), datetime.utcnow().isoformat(timespec='seconds')),
        )
        get_db().commit()
        flash('Thank you for contributing your survey response.', 'success')
        return redirect(url_for('dashboard'))
    return render_template('survey_exact.html', respondent_type=respondent_type, config=config, sections=sections, course_choices=course_choices())


def subject_mapping():
    if request.method == 'POST':
        payload, scores = build_mapping_payload('faculty')
        get_db().execute(
            'INSERT INTO subject_mappings(user_id, course_code, subject_code, year_level, responses_json, scores_json, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)',
            (session['user_id'], payload['course_code'], payload['subject_code'], payload['year_level'], json.dumps(payload), json.dumps(scores), datetime.utcnow().isoformat(timespec='seconds')),
        )
        get_db().commit()
        flash('Subject mapping submitted.', 'success')
        return redirect(url_for('dashboard'))
    return render_template('subject_mapping_exact.html', courses=course_catalog(), year_options=YEAR_OPTIONS, form_status_options=FORM_STATUS_OPTIONS, industry_awareness=INDUSTRY_AWARENESS, self_awareness=SELF_AWARENESS, practical_experience=PRACTICAL_EXPERIENCE, observed_signals=OBSERVED_SIGNALS, intro=SUBJECT_MAPPING_INTRO)


def student_checklist():
    if request.method == 'POST':
        payload, scores = build_mapping_payload('student')
        get_db().execute(
            'INSERT INTO student_checklists(user_id, course_code, year_level, responses_json, scores_json, created_at) VALUES (?, ?, ?, ?, ?, ?)',
            (session['user_id'], payload['course_code'], payload['year_level'], json.dumps(payload), json.dumps(scores), datetime.utcnow().isoformat(timespec='seconds')),
        )
        get_db().commit()
        flash('Your student mapping checklist has been submitted.', 'success')
        return redirect(url_for('dashboard'))
    return render_template('student_checklist.html', courses=course_catalog(), year_options=YEAR_OPTIONS, form_status_options=FORM_STATUS_OPTIONS, industry_awareness=INDUSTRY_AWARENESS, self_awareness=SELF_AWARENESS, practical_experience=PRACTICAL_EXPERIENCE, observed_signals=OBSERVED_SIGNALS, intro=STUDENT_CHECKLIST_INTRO)


def my_results():
    user = current_user()
    if user['user_type'] not in {'admin', 'researcher'}:
        flash('Personal submission history is not available from the dashboard.', 'error')
        return redirect(url_for('dashboard'))
    db = get_db()
    results = []
    if user['user_type'] == 'students':
        survey = db.execute("SELECT 'survey' as kind, id, created_at, course_code FROM employability_surveys WHERE user_id = ? AND respondent_type='students'", (user['id'],)).fetchall()
        checklist = db.execute("SELECT 'checklist' as kind, id, created_at, course_code FROM student_checklists WHERE user_id = ?", (user['id'],)).fetchall()
        results = list(survey) + list(checklist)
    elif user['user_type'] == 'faculty':
        survey = db.execute("SELECT 'survey' as kind, id, created_at, course_code FROM employability_surveys WHERE user_id = ? AND respondent_type='faculty'", (user['id'],)).fetchall()
        mapping = db.execute("SELECT 'mapping' as kind, id, created_at, course_code FROM subject_mappings WHERE user_id = ?", (user['id'],)).fetchall()
        results = list(survey) + list(mapping)
    elif user['user_type'] == 'industry':
        results = list(db.execute("SELECT 'survey' as kind, id, created_at, course_code FROM employability_surveys WHERE user_id = ? AND respondent_type='industry'", (user['id'],)).fetchall())
    results.sort(key=lambda x: x['created_at'], reverse=True)
    return render_template('my_results.html', results=results)


def view_submission(kind, submission_id):
    if kind not in {'survey', 'mapping', 'checklist'}:
        return redirect(url_for('dashboard'))
    row = get_submission_row(kind, submission_id)
    if not row:
        flash('Submission not found.', 'error')
        return redirect(url_for('dashboard'))
    user = current_user()
    if user['user_type'] not in {'admin', 'researcher'}:
        flash('You do not have access to that submission.', 'error')
        return redirect(url_for('dashboard'))
    if kind == 'survey':
        config = SURVEY_CONFIGS[row['respondent_type']]
        sections = build_survey_sections(row['respondent_type'])
        responses = json.loads(row['responses_json'])
        section_means = {section['key']: section_mean_for_submission(responses, section) for section in sections}
        return render_template('submission_survey.html', row=row, config=config, sections=sections, demographics=json.loads(row['demographics_json']), responses=responses, section_means=section_means, course_name_from_code=course_name_from_code, format_likert=format_likert)
    payload = json.loads(row['responses_json'])
    return render_template('submission_mapping.html', kind=kind, row=row, payload=payload, scores=json.loads(row['scores_json']), course_name_from_code=course_name_from_code, sections=mapping_submission_sections(payload, kind))


def export_submission(kind, submission_id, fmt):
    if fmt not in {'pdf', 'png'} or kind not in {'survey', 'mapping', 'checklist'}:
        return redirect(url_for('dashboard'))
    row = get_submission_row(kind, submission_id)
    if not row:
        flash('Submission not found.', 'error')
        return redirect(url_for('dashboard'))
    user = current_user()
    if user['user_type'] not in {'admin', 'researcher'}:
        flash('You do not have access to that submission.', 'error')
        return redirect(url_for('dashboard'))
    lines = export_text_for_submission(kind, row)
    filename = f'{kind}_{submission_id}.{fmt}'
    return make_pdf(lines, filename) if fmt == 'pdf' else make_png(lines, filename)


def heatmap():
    available_courses = course_choices()
    available_codes = {code for code, _ in available_courses}
    selected_course = request.args.get('course_code', 'po_honours')
    if selected_course not in available_codes and available_courses:
        selected_course = available_courses[0][0]
    year_summaries, course_mean = aggregate_heatmap(selected_course)
    return render_template(
        'heatmap.html',
        course_code=selected_course,
        course_name=course_name_from_code(selected_course),
        course_options=[{'code': code, 'name': name} for code, name in available_courses],
        year_summaries=year_summaries,
        course_mean=course_mean,
    )


def infographic():
    selected_course = request.args.get('course_code', 'po_honours')
    data = build_infographic_data(selected_course)
    return render_template('infographic.html', data=data, course_code=selected_course, course_name=course_name_from_code(selected_course))


def export_visual(page, part, fmt):
    if fmt not in {'pdf', 'png'}:
        return redirect(url_for('dashboard'))
    course_code = request.args.get('course_code', 'po_honours')
    try:
        spec = build_visual_export_spec(page, part, course_code)
    except KeyError:
        flash('That export is not available.', 'error')
        return redirect(url_for('dashboard'))
    filename = f"{page}_{part}.{fmt}"
    return render_visual_to_pdf(spec, filename) if fmt == 'pdf' else render_visual_to_png(spec, filename)



def researcher_notifications():
    user = current_user()
    settings = get_researcher_notification_settings(user['id'])
    if request.method == 'POST':
        sender_email = request.form.get('sender_email', '').strip()
        recipient_email = request.form.get('recipient_email', '').strip()
        app_password = request.form.get('smtp_app_password', '').strip()
        clear_password = request.form.get('clear_app_password') == '1'
        enabled = request.form.get('admin_signup_enabled') == '1'
        if not sender_email or not recipient_email or '@' not in sender_email or '@' not in recipient_email:
            flash('Please enter valid sender and recipient email addresses.', 'error')
            return redirect(url_for('researcher_notifications'))
        if clear_password:
            clear_researcher_app_password(user['id'])
        save_researcher_notification_settings(user['id'], sender_email, recipient_email, enabled, app_password)
        flash('Email notification settings saved.', 'success')
        return redirect(url_for('researcher_notifications'))
    return render_template('researcher_notifications.html', settings=settings)


def admin_submissions():
    db = get_db()
    users = db.execute('SELECT id, username, user_type FROM users ORDER BY user_type, username').fetchall()
    surveys = db.execute('SELECT * FROM employability_surveys ORDER BY created_at DESC').fetchall()
    mappings = db.execute('SELECT * FROM subject_mappings ORDER BY created_at DESC').fetchall()
    checklists = db.execute('SELECT * FROM student_checklists ORDER BY created_at DESC').fetchall()
    return render_template('admin_submissions.html', users=users, surveys=surveys, mappings=mappings, checklists=checklists)



def _course_code_from_name(name):
    code = re.sub(r'[^a-z0-9]+', '_', name.lower()).strip('_')
    return code[:40] or 'course'


def _parse_subject_lines(raw):
    subjects = []
    for line in (raw or '').splitlines():
        line = line.strip()
        if not line:
            continue
        if '|' in line:
            parts = [part.strip() for part in line.split('|')]
        else:
            parts = [part.strip() for part in line.split(',')]
        if len(parts) < 2:
            continue
        subject_code = parts[0]
        subject_name = parts[1]
        year_level = parts[2] if len(parts) >= 3 and parts[2] else 'Other'
        subjects.append((subject_code, subject_name, year_level))
    return subjects



def _subject_rows_from_form():
    codes = request.form.getlist('subject_code[]')
    names = request.form.getlist('subject_name[]')
    years = request.form.getlist('year_level[]')
    subjects = []
    for code, name, year in zip(codes, names, years):
        code = (code or '').strip()
        name = (name or '').strip()
        year = (year or '').strip() or 'Other'
        if code and name:
            subjects.append((code, name, year))
    return subjects


def admin_courses():
    db = get_db()
    if request.method == 'POST':
        name = request.form.get('course_name', '').strip()
        code = request.form.get('course_code', '').strip().lower()
        description = request.form.get('description', '').strip()
        if not name:
            flash('Please enter a course name.', 'error')
            return redirect(url_for('admin_courses'))
        if not code:
            code = _course_code_from_name(name)
        code = re.sub(r'[^a-z0-9_]+', '_', code).strip('_')
        if not code:
            flash('Please enter a valid course code.', 'error')
            return redirect(url_for('admin_courses'))
        try:
            db.execute(
                'INSERT INTO courses(code, name, description, created_at) VALUES (?, ?, ?, ?)',
                (code, name, description, datetime.utcnow().isoformat(timespec='seconds')),
            )
            for subject_code, subject_name, year_level in _subject_rows_from_form():
                db.execute(
                    'INSERT OR IGNORE INTO subjects(course_code, subject_code, subject_name, year_level) VALUES (?, ?, ?, ?)',
                    (code, subject_code, subject_name, year_level),
                )
            db.commit()
            flash('Course added successfully. It is now available in course selection menus.', 'success')
            return redirect(url_for('admin_courses'))
        except sqlite3.IntegrityError:
            flash('That course code already exists. Please use a different code.', 'error')
            return redirect(url_for('admin_courses'))
    courses = []
    for course in course_catalog():
        courses.append({
            'code': course['code'],
            'name': course['name'],
            'description': course.get('description', ''),
            'subjects': course.get('subjects', []),
            'subject_count': len(course.get('subjects', [])),
        })
    return render_template('admin_courses.html', courses=courses)


def add_subject(course_code):
    subject_code = request.form.get('subject_code', '').strip()
    subject_name = request.form.get('subject_name', '').strip()
    year_level = request.form.get('year_level', '').strip() or 'Other'
    if not subject_code or not subject_name:
        flash('Please enter both subject code and subject name.', 'error')
        return redirect(url_for('admin_courses'))
    db = get_db()
    try:
        db.execute(
            'INSERT INTO subjects(course_code, subject_code, subject_name, year_level) VALUES (?, ?, ?, ?)',
            (course_code, subject_code, subject_name, year_level),
        )
        db.commit()
        flash('Subject added.', 'success')
    except sqlite3.IntegrityError:
        flash('That subject code already exists for this course.', 'error')
    return redirect(url_for('admin_courses'))


def edit_subject(subject_id):
    subject_code = request.form.get('subject_code', '').strip()
    subject_name = request.form.get('subject_name', '').strip()
    year_level = request.form.get('year_level', '').strip() or 'Other'
    if not subject_code or not subject_name:
        flash('Please enter both subject code and subject name.', 'error')
        return redirect(url_for('admin_courses'))
    db = get_db()
    try:
        db.execute(
            'UPDATE subjects SET subject_code = ?, subject_name = ?, year_level = ? WHERE id = ?',
            (subject_code, subject_name, year_level, subject_id),
        )
        db.commit()
        flash('Subject updated.', 'success')
    except sqlite3.IntegrityError:
        flash('That subject code already exists for this course.', 'error')
    return redirect(url_for('admin_courses'))


def delete_subject(subject_id):
    db = get_db()
    db.execute('DELETE FROM subjects WHERE id = ?', (subject_id,))
    db.commit()
    flash('Subject deleted.', 'success')
    return redirect(url_for('admin_courses'))

def register_main_routes(app):
    app.context_processor(inject_nav)
    app.add_url_rule('/', 'index', index)
    app.add_url_rule('/dashboard', 'dashboard', login_required(dashboard))
    app.add_url_rule('/survey/<respondent_type>', 'take_survey', login_required(take_survey), methods=['GET', 'POST'])
    app.add_url_rule('/subject-mapping', 'subject_mapping', login_required(subject_mapping), methods=['GET', 'POST'])
    app.add_url_rule('/student-checklist', 'student_checklist', login_required(student_checklist), methods=['GET', 'POST'])
    app.add_url_rule('/my-results', 'my_results', login_required(my_results))
    app.add_url_rule('/submission/<kind>/<int:submission_id>', 'view_submission', login_required(view_submission))
    app.add_url_rule('/export/<kind>/<int:submission_id>/<fmt>', 'export_submission', login_required(export_submission))
    app.add_url_rule('/heatmap', 'heatmap', heatmap)
    app.add_url_rule('/infographic', 'infographic', infographic)
    app.add_url_rule('/export-visual/<page>/<part>/<fmt>', 'export_visual', export_visual)
    app.add_url_rule('/researcher/notifications', 'researcher_notifications', role_required('researcher')(researcher_notifications), methods=['GET', 'POST'])
    app.add_url_rule('/admin/submissions', 'admin_submissions', role_required('admin', 'researcher')(admin_submissions))
    app.add_url_rule('/admin/courses', 'admin_courses', role_required('admin', 'researcher')(admin_courses), methods=['GET', 'POST'])
    app.add_url_rule('/admin/courses/<course_code>/subjects/add', 'add_subject', role_required('admin', 'researcher')(add_subject), methods=['POST'])
    app.add_url_rule('/admin/subjects/<int:subject_id>/edit', 'edit_subject', role_required('admin', 'researcher')(edit_subject), methods=['POST'])
    app.add_url_rule('/admin/subjects/<int:subject_id>/delete', 'delete_subject', role_required('admin', 'researcher')(delete_subject), methods=['POST'])
