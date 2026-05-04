import io
import json

from flask import send_file
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from data import SECTION_DEFINITIONS, SECTION_ORDER, SURVEY_CONFIGS
from services import admin_dashboard_data, aggregate_heatmap, build_infographic_data, build_survey_sections, section_mean_for_submission
from utils import course_name_from_code, format_likert, mapping_submission_sections, make_data_uri_from_png

def export_text_for_submission(kind, record):
    if kind == 'survey':
        config = SURVEY_CONFIGS[record['respondent_type']]
        demographics = json.loads(record['demographics_json'])
        responses = json.loads(record['responses_json'])
        lines = [config['title'], '', f"Submitted: {record['created_at']}"]
        lines.append('')
        lines.append('Participant Information')
        lines.append(f"Course: {course_name_from_code(record['course_code'])}")
        for field in config['demographics']:
            value = demographics.get(field['name'], '')
            lines.append(f"- {field['label']} {value}")
        sections = build_survey_sections(record['respondent_type'])
        for section in sections:
            lines.append('')
            lines.append(section['title'])
            lines.append(section['definition'])
            lines.append(config['section_headers'][section['key']])
            for item in section['items']:
                lines.append(f"{item['display_number']}) {item['text']} — {format_likert(responses.get(str(item['number']), ''))}")
            lines.append(f"Section mean: {section_mean_for_submission(responses, section)}")
        return lines
    if kind in {'mapping', 'checklist'}:
        payload = json.loads(record['responses_json'])
        scores = json.loads(record['scores_json'])
        heading = 'Faculty Subject Mapping' if kind == 'mapping' else 'Student Employability Mapping Survey & Signalling Checklist'
        lines = [heading, '', f"Submitted: {record['created_at']}", f"Course: {course_name_from_code(record['course_code'])}"]
        if kind == 'mapping':
            lines.append(f"Subject: {record['subject_code']}")
        lines.append(f"Year level: {record['year_level']}")
        lines.extend(['', f"Industry Awareness score: {scores['industry_awareness']}", f"Self-Awareness score: {scores['self_awareness']}", f"Practical Experience score: {scores['practice']}", f"Observed Signals score: {scores['signals']}"])
        for section in mapping_submission_sections(payload, kind):
            lines.extend(['', section['title']])
            for entry in section['entries']:
                lines.append(f"- {entry['title']} — {entry['name']}: {entry['response_label']}")
                if entry['selected_options']:
                    for option in entry['selected_options']:
                        lines.append(f"    • {option}")
        return lines
    return ['FutureYOU IQ']


def make_pdf(lines, filename):
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 40
    for line in lines:
        if y < 40:
            pdf.showPage()
            y = height - 40
        pdf.drawString(40, y, line[:140])
        y -= 14
    pdf.save()
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name=filename, mimetype='application/pdf')


def make_png(lines, filename):
    width = 1400
    line_height = 28
    height = max(900, 50 + line_height * (len(lines) + 2))
    image = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(image)
    try:
        font = ImageFont.truetype('DejaVuSans.ttf', 22)
    except Exception:
        font = ImageFont.load_default()
    y = 30
    for line in lines:
        draw.text((30, y), line, fill=(20, 33, 61), font=font)
        y += line_height
    buffer = io.BytesIO()
    image.save(buffer, format='PNG')
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name=filename, mimetype='image/png')


def build_visual_export_spec(page, part, course_code):
    infographic = build_infographic_data(course_code)
    year_summaries, course_mean = aggregate_heatmap(course_code)
    admin = admin_dashboard_data() if page == 'admin' else None
    if page == 'infographic':
        if part == 'workforce_demographics':
            workforce = infographic.get('workforce')
            lines = [f"Course: {course_name_from_code(course_code)}"]
            if workforce:
                lines.extend([
                    f"Industry respondents: {workforce['count']}",
                    f"Mean age: {workforce['mean_age_display']}",
                    f"Mean income: {workforce['mean_income_display']}",
                    'Age ranges:',
                ])
                lines.extend([f"  - {item['label']}: {item['count']} ({item['percentage_display']})" for item in workforce['age_breakdown']])
                lines.append('Gender:')
                lines.extend([f"  - {item['label']}: {item['count']} ({item['percentage_display']})" for item in workforce['gender_breakdown']])
                lines.append('Employment status:')
                lines.extend([f"  - {item['label']}: {item['count']} ({item['percentage_display']})" for item in workforce['employment_breakdown']])
                lines.append('Income ranges:')
                lines.extend([f"  - {item['label']}: {item['count']} ({item['percentage_display']})" for item in workforce['income_breakdown']])
            else:
                lines.append('No industry workforce data is available yet.')
            return {'title': 'Demographic summary', 'type': 'text', 'lines': lines}
        if part == 'top_ranked_dimensions':
            return {'title': 'Top ranked dimensions', 'type': 'text', 'lines': [f"{i+1}. {row['title']} — {row['combined']}" for i, row in enumerate(infographic['ranking'])]}
        if part == 'dimension_means':
            return {
                'title': 'Mean rank – 8 Employability Dimensions', 'type': 'grouped_bar',
                'labels': [m['title'] for m in infographic['means']],
                'datasets': [
                    {'label': 'Faculty', 'values': [m['faculty'] or 0 for m in infographic['means']]},
                    {'label': 'Industry', 'values': [m['industry'] or 0 for m in infographic['means']]},
                    {'label': 'Students', 'values': [m['students'] or 0 for m in infographic['means']]},
                ], 'max_value': 5
            }
    if page == 'heatmap':
        if part == 'course_means':
            return {'title': 'Course means', 'type': 'bar', 'labels': ['PC1 Industry', 'PC1 Self', 'Phase 2 Practice', 'Phase 3 Signals'], 'values': [course_mean['industry_awareness'], course_mean['self_awareness'], course_mean['practice'], course_mean['signals']], 'max_value': 10}
        if part == 'activity_levels':
            return {'title': 'Activity levels', 'type': 'text', 'lines': [
                'PC1 Industry: 0–2 minimal · 3–4 moderate · 5–6 significant',
                'PC1 Self-Awareness: 0–1 minimal · 2 moderate · 3–4 significant',
                'Phase 2 Practice: 0–1 minimal · 2 moderate · 3–4 significant',
                'Observed Signals: 0–3 minimal · 4–5 moderate · 6–10 significant',
            ]}
        if part.startswith('year_'):
            year = part.split('_',1)[1]
            match = next((y for y in year_summaries if str(y['year_level']) == year), None)
            if match:
                lines = [f"Year {year} subject mapping"]
                for row in match['rows']:
                    lines.append(f"{row['subject_code']}: Industry {row['industry_awareness']}, Self {row['self_awareness']}, Practice {row['practice']}, Signals {row['signals']}")
                return {'title': f'Year {year} subject mapping', 'type': 'text', 'lines': lines}
    if page == 'admin' and admin:
        if part == 'registered_users':
            return {'title': 'Registered users by role', 'type': 'bar', 'labels': [x['user_type'].title() for x in admin['user_counts']], 'values': [x['c'] for x in admin['user_counts']], 'max_value': max([x['c'] for x in admin['user_counts']] + [1])}
        if part == 'submission_mix':
            labels = [f"{x['respondent_type']} survey" for x in admin['survey_counts']] + ['Subject mapping', 'Student checklist']
            values = [x['c'] for x in admin['survey_counts']] + [admin['mapping_count'], admin['checklist_count']]
            return {'title': 'Submission mix', 'type': 'pie', 'labels': labels, 'values': values}
        if part == 'submission_timeline':
            return {'title': 'Submission activity over time', 'type': 'line', 'labels': list(admin['timeline'].keys()), 'values': list(admin['timeline'].values()), 'max_value': max(list(admin['timeline'].values()) + [1])}
        if part == 'employability_dimensions':
            return {'title': 'Employability dimensions across groups', 'type': 'grouped_bar', 'labels': [m['title'] for m in admin['infographic']['means']], 'datasets': [
                {'label': 'Faculty', 'values': [m['faculty'] or 0 for m in admin['infographic']['means']]},
                {'label': 'Industry', 'values': [m['industry'] or 0 for m in admin['infographic']['means']]},
                {'label': 'Students', 'values': [m['students'] or 0 for m in admin['infographic']['means']]},
            ], 'max_value': 5}
        if part == 'course_mean_activity':
            return {'title': 'Course mean activity across phases', 'type': 'bar', 'labels': ['PC1 Industry', 'PC1 Self', 'Phase 2 Practice', 'Phase 3 Signals'], 'values': [admin['heatmap']['course_mean']['industry_awareness'], admin['heatmap']['course_mean']['self_awareness'], admin['heatmap']['course_mean']['practice'], admin['heatmap']['course_mean']['signals']], 'max_value': 10}
        if part == 'form_submission_counts':
            labels = [x['label'] for x in admin['form_counts']]
            values = [x['count'] for x in admin['form_counts']]
            return {'title': 'Submission count by form type', 'type': 'bar', 'labels': labels, 'values': values, 'max_value': max(values + [1])}
        if part == 'coordinators_by_domain':
            labels = [x['domain'] for x in admin['domain_counts']]
            values = [x['count'] for x in admin['domain_counts']]
            return {'title': 'Course coordinators by domain', 'type': 'bar', 'labels': labels, 'values': values, 'max_value': max(values + [1]), 'horizontal': True}
        if part == 'combined_dimension_strength':
            vals = [row['combined'] for row in admin['infographic']['ranking']]
            return {'title': 'Combined dimension strength', 'type': 'bar', 'labels': [m['title'] for m in admin['infographic']['ranking']], 'values': vals, 'max_value': 5}
        if part == 'top_ranked_dimensions':
            return {'title': 'Top ranked dimensions', 'type': 'text', 'lines': [f"{i+1}. {row['title']} — {row['combined']}" for i, row in enumerate(admin['infographic']['ranking'])]}
        if part == 'workforce_summary':
            workforce = admin['infographic'].get('workforce')
            lines = []
            if workforce:
                lines.extend([
                    f"Industry respondents: {workforce['count']}",
                    f"Mean age: {workforce['mean_age_display']}",
                    f"Mean income: {workforce['mean_income_display']}",
                    'Age ranges:',
                ])
                lines.extend([f"  - {item['label']}: {item['count']} ({item['percentage_display']})" for item in workforce['age_breakdown']])
                lines.append('Gender:')
                lines.extend([f"  - {item['label']}: {item['count']} ({item['percentage_display']})" for item in workforce['gender_breakdown']])
                lines.append('Employment status:')
                lines.extend([f"  - {item['label']}: {item['count']} ({item['percentage_display']})" for item in workforce['employment_breakdown']])
                lines.append('Income ranges:')
                lines.extend([f"  - {item['label']}: {item['count']} ({item['percentage_display']})" for item in workforce['income_breakdown']])
            else:
                lines.append('No industry workforce data is available yet.')
            return {'title': 'Demographic summary', 'type': 'text', 'lines': lines}
    raise KeyError(f'Unknown export request: {page}/{part}')


def create_visual_png_buffer(spec):
    width, height = 1600, 960
    image = Image.new('RGB', (width, height), '#f4f7fb')
    draw = ImageDraw.Draw(image)
    try:
        title_font = ImageFont.truetype('DejaVuSans-Bold.ttf', 42)
        sub_font = ImageFont.truetype('DejaVuSans.ttf', 24)
        small_font = ImageFont.truetype('DejaVuSans.ttf', 20)
    except Exception:
        title_font = sub_font = small_font = ImageFont.load_default()
    colors = ['#163d82', '#3b82f6', '#ff8fab', '#ffb86b', '#59c3c3', '#98d8aa']
    draw.rounded_rectangle((40, 40, width-40, height-40), 28, fill='white', outline='#d7e3f5', width=2)
    draw.text((80, 78), spec['title'], fill='#163d82', font=title_font)
    top = 170
    if spec['type'] == 'text':
        y = top
        for line in spec.get('lines', []):
            draw.text((90, y), line, fill='#24334d', font=sub_font)
            y += 44
    elif spec['type'] in {'bar', 'grouped_bar', 'line'}:
        left, right, bottom = 120, width-90, height-140
        draw.line((left, top, left, bottom), fill='#8aa1c6', width=3)
        draw.line((left, bottom, right, bottom), fill='#8aa1c6', width=3)
        labels = spec['labels']
        max_value = spec.get('max_value') or max(spec.get('values', [1]) or [1])
        if spec['type'] == 'bar':
            vals = spec['values']
            n = len(vals)
            slot = (right-left) / max(n,1)
            bar_w = slot * 0.55
            for i,(label,val) in enumerate(zip(labels, vals)):
                x = left + i*slot + (slot-bar_w)/2
                bar_h = 0 if max_value == 0 else (bottom-top-40) * (val/max_value)
                draw.rounded_rectangle((x, bottom-bar_h, x+bar_w, bottom), 12, fill=colors[i % len(colors)])
                draw.text((x, bottom+12), str(label)[:18], fill='#24334d', font=small_font)
                draw.text((x, bottom-bar_h-28), str(val), fill='#163d82', font=small_font)
        elif spec['type'] == 'grouped_bar':
            datasets = spec['datasets']
            n = len(labels)
            m = len(datasets)
            slot = (right-left) / max(n,1)
            bar_w = min(30, slot/(m+1))
            for i,label in enumerate(labels):
                start_x = left + i*slot + slot*0.15
                for j,ds in enumerate(datasets):
                    val = ds['values'][i]
                    bar_h = 0 if max_value == 0 else (bottom-top-80)*(val/max_value)
                    x = start_x + j*(bar_w+8)
                    draw.rounded_rectangle((x, bottom-bar_h, x+bar_w, bottom), 10, fill=colors[j % len(colors)])
                draw.text((start_x, bottom+12), str(label)[:18], fill='#24334d', font=small_font)
            legend_y = top-10
            for j,ds in enumerate(datasets):
                x = left + j*220
                draw.rectangle((x, legend_y, x+20, legend_y+20), fill=colors[j % len(colors)])
                draw.text((x+30, legend_y-2), ds['label'], fill='#24334d', font=small_font)
        else:
            vals = spec['values']
            n = len(vals)
            pts = []
            slot = (right-left) / max(n-1,1)
            for i,val in enumerate(vals):
                x = left + i*slot
                y = bottom - ((bottom-top-60) * (val/max_value if max_value else 0))
                pts.append((x,y))
                draw.ellipse((x-6,y-6,x+6,y+6), fill=colors[0])
                draw.text((x-10, bottom+14), str(labels[i])[:10], fill='#24334d', font=small_font)
            if len(pts) > 1:
                draw.line(pts, fill=colors[0], width=5)
    elif spec['type'] == 'pie':
        labels = spec['labels']; vals = spec['values']
        total = sum(vals) or 1
        bbox = (170, 210, 760, 800)
        start = -90
        for i,(label,val) in enumerate(zip(labels, vals)):
            end = start + (val/total)*360
            draw.pieslice(bbox, start, end, fill=colors[i % len(colors)], outline='white')
            start = end
        ly = 240
        for i,(label,val) in enumerate(zip(labels, vals)):
            draw.rectangle((920, ly, 950, ly+30), fill=colors[i % len(colors)])
            draw.text((970, ly+2), f"{label} — {val}", fill='#24334d', font=sub_font)
            ly += 52
    buf = io.BytesIO()
    image.save(buf, format='PNG')
    buf.seek(0)
    return buf


def render_visual_to_png(spec, filename):
    png_buffer = create_visual_png_buffer(spec)
    return send_file(png_buffer, as_attachment=True, download_name=filename, mimetype='image/png')


def render_visual_to_pdf(spec, filename):
    png_buffer = create_visual_png_buffer(spec)
    pdf_buffer = io.BytesIO()
    pdf = canvas.Canvas(pdf_buffer, pagesize=A4)
    width, height = A4
    from reportlab.lib.utils import ImageReader
    img = ImageReader(png_buffer)
    pdf.drawImage(img, 20, 90, width=width-40, height=height-120, preserveAspectRatio=True, mask='auto')
    pdf.save()
    pdf_buffer.seek(0)
    return send_file(pdf_buffer, as_attachment=True, download_name=filename, mimetype='application/pdf')
