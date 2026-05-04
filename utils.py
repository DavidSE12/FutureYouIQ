import base64
import io

from flask import request

from data import (
    COURSES, INDUSTRY_AWARENESS, SELF_AWARENESS, PRACTICAL_EXPERIENCE, OBSERVED_SIGNALS, LIKERT_OPTIONS,
)

LIKERT_LABELS = dict(LIKERT_OPTIONS)

def parse_multiselect(name):
    values = request.form.getlist(name)
    other = request.form.get(f'{name}_other', '').strip()
    if other:
        values.append(f'Other: {other}')
    return values


def _fallback_course_catalog():
    return [
        {
            'code': course['code'],
            'name': course['name'],
            'description': course.get('description', ''),
            'subjects': [
                {'subject_code': c, 'subject_name': n, 'year_level': y}
                for c, n, y in course.get('subjects', [])
            ],
        }
        for course in COURSES
    ]


def course_catalog():
    try:
        from database import get_db
        db = get_db()
        course_rows = db.execute("SELECT code, name, COALESCE(description, '') AS description FROM courses ORDER BY name").fetchall()
        subject_rows = db.execute('SELECT id, course_code, subject_code, subject_name, year_level FROM subjects ORDER BY course_code, year_level, subject_code').fetchall()
    except Exception:
        return _fallback_course_catalog()

    subjects_by_course = {}
    for row in subject_rows:
        subjects_by_course.setdefault(row['course_code'], []).append({
            'id': row['id'],
            'subject_code': row['subject_code'],
            'subject_name': row['subject_name'],
            'year_level': row['year_level'],
        })

    return [
        {
            'code': row['code'],
            'name': row['name'],
            'description': row['description'],
            'subjects': subjects_by_course.get(row['code'], []),
        }
        for row in course_rows
    ]


def course_choices():
    return [(course['code'], course['name']) for course in course_catalog()]


def subject_choices(course_code):
    for course in course_catalog():
        if course['code'] == course_code:
            return course['subjects']
    return []


def mapping_score_label(value, phase):
    if phase == 'industry_awareness':
        if value <= 2:
            return 'Minimal activity'
        if value <= 4:
            return 'Moderate activity'
        return 'Significant activity'
    if phase in ('self_awareness', 'practice'):
        if value <= 1:
            return 'Minimal activity'
        if value == 2:
            return 'Moderate activity'
        return 'Significant activity'
    if phase == 'signals':
        if value <= 3:
            return 'Minimal activity'
        if value <= 5:
            return 'Moderate activity'
        return 'Significant activity'
    return ''


def score_badge_class(value, phase):
    return {
        'Minimal activity': 'score-min',
        'Moderate activity': 'score-mid',
        'Significant activity': 'score-max',
    }.get(mapping_score_label(value, phase), 'score-min')


def course_name_from_code(code):
    for course in course_catalog():
        if course['code'] == code:
            return course['name']
    return code or ''


def format_likert(value):
    if value in (None, ''):
        return ''
    return f"{value} - {LIKERT_LABELS.get(str(value), value)}"


def find_mapping_config(key, kind='mapping'):
    groups = [
        ('industry_awareness', INDUSTRY_AWARENESS, 'binary'),
        ('self_awareness', SELF_AWARENESS, 'binary'),
        ('practical_experience', PRACTICAL_EXPERIENCE, 'ternary'),
        ('observed_signals', OBSERVED_SIGNALS, 'binary'),
    ]
    for section_key, items, mode in groups:
        for item in items:
            if item['key'] == key:
                return section_key, item, mode
    return None, None, 'binary'


def mapping_submission_sections(payload, kind='mapping'):
    section_defs = [
        ('industry_awareness', 'PC Phase 1 - Industry Awareness', INDUSTRY_AWARENESS, 'binary'),
        ('self_awareness', 'PC Phase 1 - Self-Awareness', SELF_AWARENESS, 'binary'),
        ('practical_experience', 'Phase 2 - Practical Experience', PRACTICAL_EXPERIENCE, 'ternary'),
        ('observed_signals', 'Phase 3 - Observed Signals', OBSERVED_SIGNALS, 'binary'),
    ]
    built = []
    for section_key, title, configs, mode in section_defs:
        entries = []
        entry_map = {item['key']: item for item in payload.get(section_key, [])}
        for cfg in configs:
            answer = entry_map.get(cfg['key'], {})
            if mode == 'ternary':
                mode_value = str(answer.get('mode', '0'))
                if mode_value == '0':
                    response_label = 'No / Not a subject requirement'
                elif mode_value == '1':
                    response_label = 'Yes 1'
                else:
                    response_label = 'Yes 2'
            else:
                response_label = 'Yes' if answer.get('present') else 'No'
            entries.append({
                'title': cfg['title'],
                'name': cfg['name'],
                'description': cfg['description'],
                'question': cfg['question'],
                'hint': cfg['hint'],
                'response_label': response_label,
                'selected_options': answer.get('options', []),
            })
        built.append({'key': section_key, 'title': title, 'entries': entries})
    return built


def make_data_uri_from_png(buffer):
    import base64
    encoded = base64.b64encode(buffer.getvalue()).decode('ascii')
    return f'data:image/png;base64,{encoded}'
