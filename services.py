import json
from collections import defaultdict
from statistics import mean

from flask import request, session

from data import (
    INDUSTRY_AWARENESS, SELF_AWARENESS, PRACTICAL_EXPERIENCE, OBSERVED_SIGNALS,
    SECTION_DEFINITIONS, SECTION_ORDER, SURVEY_CONFIGS, EMPLOYABILITY_ITEM_TEXTS_BY_ROLE, DOMAINS,
)
from database import get_db
from utils import parse_multiselect, course_name_from_code, mapping_score_label

def build_mapping_payload(kind='faculty'):
    sections = []
    industry_entries = []
    for item in INDUSTRY_AWARENESS:
        present = request.form.get(f"{item['key']}_present", '0')
        industry_entries.append({'key': item['key'], 'present': present == '1', 'options': parse_multiselect(f"{item['key']}_options")})
    self_entries = []
    for item in SELF_AWARENESS:
        present = request.form.get(f"{item['key']}_present", '0')
        self_entries.append({'key': item['key'], 'present': present == '1', 'options': parse_multiselect(f"{item['key']}_options")})
    practice_entries = []
    for item in PRACTICAL_EXPERIENCE:
        mode = request.form.get(f"{item['key']}_mode", '0')
        practice_entries.append({'key': item['key'], 'mode': mode, 'options': parse_multiselect(f"{item['key']}_options")})
    signal_entries = []
    for item in OBSERVED_SIGNALS:
        present = request.form.get(f"{item['key']}_present", '0')
        signal_entries.append({'key': item['key'], 'present': present == '1', 'options': parse_multiselect(f"{item['key']}_options")})
    scores = {
        'industry_awareness': sum(1 for x in industry_entries if x['present']),
        'self_awareness': sum(1 for x in self_entries if x['present']),
        'practice': sum(1 for x in practice_entries if x['mode'] in ('1', '2')),
        'signals': sum(1 for x in signal_entries if x['present']),
    }
    payload = {
        'course_code': request.form['course_code'],
        'year_level': request.form['year_level'],
        'industry_awareness': industry_entries,
        'self_awareness': self_entries,
        'practical_experience': practice_entries,
        'observed_signals': signal_entries,
        'status': {
            'instructions_complete': request.form.get('instructions_complete', '2'),
            'phase1_complete': request.form.get('phase1_complete', '2'),
            'phase1self_complete': request.form.get('phase1self_complete', '2'),
            'phase2_complete': request.form.get('phase2_complete', '2'),
            'phase3_complete': request.form.get('phase3_complete', '2'),
        },
    }
    if kind == 'faculty':
        payload['subject_code'] = request.form['subject_code']
    return payload, scores


def build_survey_sections(respondent_type='students'):
    sections = []
    item_texts = EMPLOYABILITY_ITEM_TEXTS_BY_ROLE[respondent_type]
    display_offset = {'industry': 8, 'faculty': 5, 'students': 5}[respondent_type]
    for key, title, start, end in SECTION_ORDER:
        section_items = []
        for item_no in range(start + 1, end + 1):
            section_items.append({'number': item_no, 'display_number': item_no + display_offset, 'text': item_texts[item_no - 1]})
        sections.append({'key': key, 'title': title, 'definition': SECTION_DEFINITIONS[key], 'items': section_items})
    return sections


def section_mean_for_submission(responses, section):
    vals = []
    for item in section['items']:
        val = responses.get(str(item['number']))
        if val and str(val).isdigit():
            vals.append(int(val))
    return round(mean(vals), 2) if vals else 0.0


def aggregate_survey_means(course_code):
    rows = get_db().execute('SELECT respondent_type, responses_json FROM employability_surveys WHERE course_code = ?', (course_code,)).fetchall()
    grouped = {'faculty': defaultdict(list), 'industry': defaultdict(list), 'students': defaultdict(list)}
    for row in rows:
        responses = json.loads(row['responses_json'])
        sections = build_survey_sections(row['respondent_type'])
        for section in sections:
            grouped[row['respondent_type']][section['key']].append(section_mean_for_submission(responses, section))
    result = {}
    for role, mapping in grouped.items():
        result[role] = {key: (round(mean(vals), 2) if vals else None) for key, vals in mapping.items()}
    return result


def aggregate_heatmap(course_code):
    rows = get_db().execute('SELECT * FROM subject_mappings WHERE course_code = ? ORDER BY year_level, subject_code, created_at', (course_code,)).fetchall()
    by_year = defaultdict(list)
    for row in rows:
        score = json.loads(row['scores_json'])
        by_year[row['year_level']].append({
            'id': row['id'],
            'subject_code': row['subject_code'],
            'industry_awareness': score['industry_awareness'],
            'self_awareness': score['self_awareness'],
            'practice': score['practice'],
            'signals': score['signals'],
        })
    year_summaries = []
    course_level = {'industry_awareness': [], 'self_awareness': [], 'practice': [], 'signals': []}
    for year in sorted(by_year.keys(), key=lambda x: (x=='Other', x)):
        items = by_year[year]
        summary = {
            'year_level': year,
            'count': len(items),
            'rows': items,
            'mean_industry_awareness': round(mean([x['industry_awareness'] for x in items]), 2) if items else 0,
            'mean_self_awareness': round(mean([x['self_awareness'] for x in items]), 2) if items else 0,
            'mean_practice': round(mean([x['practice'] for x in items]), 2) if items else 0,
            'mean_signals': round(mean([x['signals'] for x in items]), 2) if items else 0,
        }
        year_summaries.append(summary)
        course_level['industry_awareness'].append(summary['mean_industry_awareness'])
        course_level['self_awareness'].append(summary['mean_self_awareness'])
        course_level['practice'].append(summary['mean_practice'])
        course_level['signals'].append(summary['mean_signals'])
    course_mean = {k: round(mean(v), 2) if v else 0 for k, v in course_level.items()}
    return year_summaries, course_mean


def aggregate_workforce(course_code):
    rows = get_db().execute("SELECT demographics_json FROM employability_surveys WHERE course_code = ? AND respondent_type = 'industry'", (course_code,)).fetchall()
    demo = [json.loads(r['demographics_json']) for r in rows]
    if not demo:
        return None

    age_options = ['18-23','24-29','30-34','35-39','40-44','45-49','50-54','55-59','60+']
    gender_options = ['Woman', 'Man', 'Non-binary', 'Other', 'Prefer not to say']
    employment_options = ['Full time', 'Part time', 'Casual', 'Contractor', 'Self-employed', 'Other']
    income_options = ['$0-14,000','$15-29,000','$30-44,000','$45-59,000','$60-74,000','$75-89,000','$90,000+']

    def pct(part, total):
        return round((part / total) * 100, 2) if total else None

    def display_percent(value):
        if value is None:
            return 'Not available'
        return f"{value:g}%"

    def display_number(value):
        if value is None:
            return 'Not available'
        return f"{value:g}"

    def display_money(value):
        if value is None:
            return 'Not available'
        return f"${value:,.0f}"

    def build_breakdown(options, key):
        valid_values = [d.get(key) for d in demo if d.get(key) in options]
        total = len(valid_values)
        rows = []
        for option in options:
            count = valid_values.count(option)
            percentage = pct(count, total)
            rows.append({
                'label': option,
                'count': count,
                'percentage': percentage,
                'percentage_display': display_percent(percentage) if total else '0%',
                'display': f"{count} ({display_percent(percentage) if total else '0%'})",
            })
        return rows, total

    age_mid = {'18-23':20,'24-29':26,'30-34':32,'35-39':37,'40-44':42,'45-49':47,'50-54':52,'55-59':57,'60+':60}
    income_mid = {'$0-14,000':7000,'$15-29,000':22000,'$30-44,000':37000,'$45-59,000':52000,'$60-74,000':67000,'$75-89,000':82000,'$90,000+':90000}

    ages = [age_mid[d.get('age')] for d in demo if d.get('age') in age_mid]
    incomes = [income_mid[d.get('income')] for d in demo if d.get('income') in income_mid]

    age_breakdown, age_total = build_breakdown(age_options, 'age')
    gender_breakdown, gender_total = build_breakdown(gender_options, 'gender')
    employment_breakdown, employment_total = build_breakdown(employment_options, 'employment')
    income_breakdown, income_total = build_breakdown(income_options, 'income')

    gender_distribution = ' / '.join(
        f"{item['label']} {item['percentage_display']}" for item in gender_breakdown if item['count']
    ) or 'Not available'
    full_time_row = next((item for item in employment_breakdown if item['label'] == 'Full time'), None)
    full_time_pct = full_time_row['percentage'] if full_time_row and employment_total else None

    mean_age = round(mean(ages), 2) if ages else None
    mean_income = round(mean(incomes), 2) if incomes else None

    role_counts = defaultdict(int)
    for d in demo:
        role = (d.get('role') or '').strip() or 'Unspecified'
        role_counts[role] += 1

    return {
        'count': len(demo),
        'mean_age': mean_age,
        'mean_age_display': display_number(mean_age),
        'gender_distribution': gender_distribution,
        'gender_counts': {item['label']: item['count'] for item in gender_breakdown},
        'pct_full_time': full_time_pct,
        'pct_full_time_display': display_percent(full_time_pct),
        'mean_income': mean_income,
        'mean_income_display': display_money(mean_income),
        'role_counts': dict(sorted(role_counts.items(), key=lambda x: x[1], reverse=True)),
        'age_breakdown': age_breakdown,
        'gender_breakdown': gender_breakdown,
        'employment_breakdown': employment_breakdown,
        'income_breakdown': income_breakdown,
        'age_total': age_total,
        'gender_total': gender_total,
        'employment_total': employment_total,
        'income_total': income_total,
    }


def score_level(value, phase):
    label = mapping_score_label(value, phase)
    return {'Minimal activity': 1, 'Moderate activity': 2, 'Significant activity': 3}.get(label, 1)


def build_infographic_data(course_code):
    survey_means = aggregate_survey_means(course_code)
    workforce = aggregate_workforce(course_code)
    combined = []
    for key, title, _, _ in SECTION_ORDER:
        vals = [v for v in [survey_means['faculty'].get(key), survey_means['industry'].get(key), survey_means['students'].get(key)] if v is not None]
        combined.append({'key': key, 'title': title.replace('SECTION ', '').split(': ', 1)[1], 'faculty': survey_means['faculty'].get(key), 'industry': survey_means['industry'].get(key), 'students': survey_means['students'].get(key), 'combined': round(mean(vals), 2) if vals else 0})
    ranking = sorted(combined, key=lambda x: x['combined'], reverse=True)
    return {'means': combined, 'ranking': ranking, 'workforce': workforce}


def get_submission_row(kind, submission_id):
    db = get_db()
    table = {'survey': 'employability_surveys', 'mapping': 'subject_mappings', 'checklist': 'student_checklists'}[kind]
    return db.execute(f'SELECT * FROM {table} WHERE id = ?', (submission_id,)).fetchone()


def admin_dashboard_data():
    db = get_db()
    user_counts = db.execute('SELECT user_type, COUNT(*) c FROM users GROUP BY user_type').fetchall()
    survey_counts = db.execute('SELECT respondent_type, COUNT(*) c FROM employability_surveys GROUP BY respondent_type').fetchall()
    survey_count_map = {row['respondent_type']: row['c'] for row in survey_counts}
    mapping_count = db.execute('SELECT COUNT(*) c FROM subject_mappings').fetchone()['c']
    checklist_count = db.execute('SELECT COUNT(*) c FROM student_checklists').fetchone()['c']
    form_counts = [
        {'label': 'Student Employability Survey', 'count': survey_count_map.get('students', 0)},
        {'label': 'Faculty Employability Survey', 'count': survey_count_map.get('faculty', 0)},
        {'label': 'Industry Employability Survey', 'count': survey_count_map.get('industry', 0)},
        {'label': 'Student Signalling Checklist', 'count': checklist_count},
        {'label': 'Subject Mapping Survey', 'count': mapping_count},
    ]
    raw_domain_counts = db.execute(
        "SELECT COALESCE(NULLIF(domain, ''), 'Unspecified') AS domain, COUNT(*) c FROM users WHERE user_type = 'admin' GROUP BY COALESCE(NULLIF(domain, ''), 'Unspecified')"
    ).fetchall()
    domain_map = {row['domain']: row['c'] for row in raw_domain_counts}
    domain_counts = [{'domain': domain, 'count': domain_map.get(domain, 0)} for domain in DOMAINS]
    if domain_map.get('Unspecified'):
        domain_counts.append({'domain': 'Unspecified', 'count': domain_map['Unspecified']})
    admin_accounts = db.execute(
        """
        SELECT username, COALESCE(NULLIF(domain, ''), 'Unspecified') AS domain, created_at
        FROM users
        WHERE user_type = 'admin'
        ORDER BY domain, username
        """
    ).fetchall()
    timeline = defaultdict(int)
    for table in ('employability_surveys', 'subject_mappings', 'student_checklists'):
        for row in db.execute(f'SELECT created_at FROM {table}').fetchall():
            day = (row['created_at'] or '')[:10]
            if day:
                timeline[day] += 1
    infographic = build_infographic_data('po_honours')
    year_summaries, course_mean = aggregate_heatmap('po_honours')
    return {
        'user_counts': [dict(row) for row in user_counts],
        'survey_counts': [dict(row) for row in survey_counts],
        'form_counts': form_counts,
        'domain_counts': domain_counts,
        'admin_accounts': [dict(row) for row in admin_accounts],
        'mapping_count': mapping_count,
        'checklist_count': checklist_count,
        'timeline': dict(sorted(timeline.items())),
        'infographic': infographic,
        'heatmap': {'years': year_summaries, 'course_mean': course_mean},
    }
