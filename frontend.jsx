import React, { useEffect, useMemo, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import Chart from 'chart.js/auto';

const navData = window.__NAV_DATA__ || {};
const pageData = window.__PAGE_DATA__ || null;

const CHART_COLORS = ['#163d82', '#5b8def', '#1fa971', '#d9b652', '#d95e5e', '#7c5cff', '#21a4b5', '#f28b54', '#88a1c7'];

Chart.defaults.color = '#617794';
Chart.defaults.font.family = 'Inter, Segoe UI, Arial, sans-serif';
Chart.defaults.elements.bar.borderRadius = 12;
Chart.defaults.elements.bar.borderSkipped = false;
Chart.defaults.elements.line.borderWidth = 3;
Chart.defaults.elements.point.radius = 4;
Chart.defaults.elements.point.hoverRadius = 7;


const ICONS = {
  admin: '📊'
};

function HeroVisual({ src, alt, fallback }) {
  if (src) {
    return (
      <div className="hero-visual image-panel">
        <img className="hero-panel-image" src={src} alt={alt || 'Page visual'} />
      </div>
    );
  }
  return <div className="hero-visual role-badge">{fallback || '💡'}</div>;
}

const baseChartOptions = (extra = {}) => ({
  responsive: true,
  maintainAspectRatio: false,
  animation: {
    duration: 1800,
    easing: 'easeOutElastic',
    animateRotate: true,
    animateScale: true,
  },
  plugins: {
    legend: { labels: { usePointStyle: true, boxWidth: 10, padding: 18, font: { weight: '700' } } },
    tooltip: { backgroundColor: '#0d2a5d', titleFont: { weight: '800' }, bodyFont: { weight: '600' }, padding: 12, cornerRadius: 14 }
  },
  ...extra,
});


function visualExportHref(page, part, fmt, courseCode) {
  return `/export-visual/${page}/${part}/${fmt}?course_code=${encodeURIComponent(courseCode || 'po_honours')}`;
}

function ExportButtons({ page, part, courseCode, compact = false }) {
  return (
    <div className={`export-row ${compact ? 'compact' : ''}`}>
      <a className="btn export-btn" href={visualExportHref(page, part, 'pdf', courseCode)}>PDF</a>
      <a className="btn export-btn" href={visualExportHref(page, part, 'png', courseCode)}>PNG</a>
    </div>
  );
}

function Navbar() {
  const links = navData.links || [];
  return (
    <header className="site-header react-header">
      <a href="/" className="brand">
        <img src="/static/images/logo.png" alt="FutureYOU IQ logo" />
        <div>
          <div className="brand-title">FutureYOU IQ</div>
          <div className="brand-subtitle">Graduate Employability Cycle of Learning Platform</div>
        </div>
      </a>
      <nav className="nav-links">
        {links.map((link) => <a key={link.href} href={link.href}>{link.label}</a>)}
      </nav>
    </header>
  );
}

function HomePage({ authenticated, dashboard_url, login_url, register_url }) {
  return (
    <div className="react-page">
      <section className="hero-banner home-hero">
        <div>
          <span className="eyebrow">Evidence-based collaboration for employability development</span>
          <h1>Bring surveys, subject mapping, heatmaps and course summaries together in one professional workspace.</h1>
          <p className="lead">FutureYOU IQ supports faculty, industry and students to contribute in meaningful ways, while giving administrators a clear picture of engagement, alignment and course-wide outcomes.</p>
          <div className="hero-actions">
            {authenticated ? (
              <a className="btn primary" href={dashboard_url}>Go to dashboard</a>
            ) : (
              <>
                <a className="btn primary" href={login_url}>Sign in</a>
                <a className="btn" href={register_url}>Create account</a>
              </>
            )}
          </div>
        </div>
        <div className="hero-visual-grid">
          <div className="floating-stat">Heatmaps</div>
          <div className="floating-stat">Infographics</div>
          <div className="floating-stat">Role-based tasks</div>
          <div className="floating-stat">Downloadable results</div>
        </div>
      </section>
      <section className="card-grid two">
        <article className="card elevated hoverable">
          <h2>A structured pathway</h2>
          <p>This platform follows the sequence of preparation, practice and presentation so that each contribution sits within the Graduate Employability Cycle of Learning framework.</p>
        </article>
        <article className="card elevated hoverable">
          <h2>Thank you for contributing</h2>
          <p>Every survey response, mapping activity and checklist submission helps strengthen the evidence base for improving current and future graduate employability.</p>
        </article>
      </section>
    </div>
  );
}

function DashboardPage(data) {
  return (
    <div className="react-page">
      <section className="hero-banner compact dashboard-hero">
        <div>
          <span className="eyebrow">{data.heroTag}</span>
          <h1>{data.title}</h1>
          <p className="lead">{data.subtitle}</p>
        </div>
        <HeroVisual src={data.heroImage} alt={`${data.title} visual`} fallback={ICONS[data.role] || '💡'} />
      </section>
      <div className="card-grid two">
        <CardList title="Your inputs" items={data.inputs} />
        <CardList title="Shared course outputs" items={data.outputs} />
      </div>
      {data.latest && data.latest.length > 0 ? (
        <section className="card-grid two">
          {data.latest.map((item) => (
            <article className="card elevated hoverable" key={item.label}>
              <h3>{item.label}</h3>
              <p>{item.value}</p>
            </article>
          ))}
        </section>
      ) : null}
    </div>
  );
}

function CardList({ title, items }) {
  return (
    <section className="card elevated">
      <h2>{title}</h2>
      <div className="stack-actions">
        {items.map((item) => (
          <a className="action-tile interactive" href={item.href} key={item.href}>
            <strong>{item.title}</strong>
            <span>{item.description}</span>
          </a>
        ))}
      </div>
    </section>
  );
}

function ChartCard({ title, children, canvasRef, height = 'standard', page, exportKey, courseCode }) {
  return (
    <article className={`card elevated hoverable chart-card chart-card-${height}`}>
      <div className="chart-card-head">
        <h3>{title}</h3>
        {page && exportKey ? <ExportButtons page={page} part={exportKey} courseCode={courseCode} compact /> : null}
      </div>
      {children || <div className={`chart-wrap chart-wrap-${height} chart-burst`}><canvas ref={canvasRef}></canvas></div>}
    </article>
  );
}

function useChart(configFactory, deps) {
  const ref = useRef(null);
  useEffect(() => {
    if (!ref.current) return;
    const chart = new Chart(ref.current, configFactory());
    return () => chart.destroy();
  }, deps);
  return ref;
}

function AdminPage(data) {
  const [showCoordinatorPanel, setShowCoordinatorPanel] = useState(false);
  const workforce = data.workforce || null;

  const roleChartRef = useChart(() => ({
    type: 'bar',
    data: {
      labels: data.user_counts.map((x) => x.user_type),
      datasets: [{ label: 'Users', data: data.user_counts.map((x) => x.c), backgroundColor: CHART_COLORS }],
    },
    options: baseChartOptions({ plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, grid: { color: 'rgba(97,119,148,.16)' } }, x: { grid: { display: false } } } }),
  }), [JSON.stringify(data.user_counts)]);

  const submissionChartRef = useChart(() => ({
    type: 'doughnut',
    data: {
      labels: [...data.survey_counts.map((x) => `${x.respondent_type} survey`), 'Subject mapping', 'Student checklist'],
      datasets: [{ data: [...data.survey_counts.map((x) => x.c), data.mapping_count, data.checklist_count], backgroundColor: CHART_COLORS, borderColor: '#ffffff', borderWidth: 3 }],
    },
    options: baseChartOptions({ cutout: '66%' }),
  }), [JSON.stringify(data.survey_counts), data.mapping_count, data.checklist_count]);

  const timelineChartRef = useChart(() => ({
    type: 'line',
    data: {
      labels: Object.keys(data.timeline),
      datasets: [{ label: 'All submissions', data: Object.values(data.timeline), tension: 0.38, fill: true, borderColor: '#163d82', backgroundColor: 'rgba(22,61,130,.10)', pointBackgroundColor: '#163d82' }],
    },
    options: baseChartOptions({ scales: { y: { beginAtZero: true, grid: { color: 'rgba(97,119,148,.16)' } }, x: { grid: { display: false } } } }),
  }), [JSON.stringify(data.timeline)]);

  const dimensionChartRef = useChart(() => ({
    type: 'radar',
    data: {
      labels: data.means.map((m) => m.title),
      datasets: [
        { label: 'Faculty', data: data.means.map((m) => m.faculty || 0), borderColor: CHART_COLORS[0], backgroundColor: 'rgba(22,61,130,.12)' },
        { label: 'Industry', data: data.means.map((m) => m.industry || 0), borderColor: CHART_COLORS[2], backgroundColor: 'rgba(31,169,113,.12)' },
        { label: 'Students', data: data.means.map((m) => m.students || 0), borderColor: CHART_COLORS[1], backgroundColor: 'rgba(91,141,239,.12)' },
      ],
    },
    options: baseChartOptions({ scales: { r: { suggestedMin: 0, suggestedMax: 5, ticks: { stepSize: 1, backdropColor: 'transparent' }, grid: { color: 'rgba(97,119,148,.18)' } } } }),
  }), [JSON.stringify(data.means)]);

  const heatmapMeanRef = useChart(() => ({
    type: 'bar',
    data: {
      labels: ['PC1 Industry', 'PC1 Self', 'Phase 2 Practice', 'Phase 3 Signals'],
      datasets: [{ label: 'Course mean', data: [data.course_mean.industry_awareness, data.course_mean.self_awareness, data.course_mean.practice, data.course_mean.signals], backgroundColor: CHART_COLORS.slice(0, 4) }],
    },
    options: baseChartOptions({ plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, grid: { color: 'rgba(97,119,148,.16)' } }, x: { grid: { display: false } } } }),
  }), [JSON.stringify(data.course_mean)]);

  const dimensionGapRef = useChart(() => ({
    type: 'polarArea',
    data: {
      labels: data.means.map((m) => m.title),
      datasets: [{ label: 'Combined mean', data: data.means.map((m) => ((m.faculty || 0) + (m.industry || 0) + (m.students || 0)) / [m.faculty, m.industry, m.students].filter((v) => v !== null && v !== undefined).length), backgroundColor: CHART_COLORS.map((c) => `${c}88`) }],
    },
    options: baseChartOptions({ scales: { r: { suggestedMin: 0, suggestedMax: 5, ticks: { backdropColor: 'transparent' } } } }),
  }), [JSON.stringify(data.means)]);

  const formCountRef = useChart(() => ({
    type: 'bar',
    data: {
      labels: data.form_counts.map((x) => x.label),
      datasets: [{ label: 'Submissions', data: data.form_counts.map((x) => x.count), backgroundColor: CHART_COLORS }],
    },
    options: baseChartOptions({ plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, ticks: { precision: 0, stepSize: 1 }, grid: { color: 'rgba(97,119,148,.16)' } }, x: { grid: { display: false } } } }),
  }), [JSON.stringify(data.form_counts)]);

  const domainChartRef = useChart(() => ({
    type: 'bar',
    data: {
      labels: data.domain_counts.map((x) => x.domain),
      datasets: [{ label: 'Course coordinators', data: data.domain_counts.map((x) => x.count), backgroundColor: CHART_COLORS }],
    },
    options: baseChartOptions({ indexAxis: 'y', plugins: { legend: { display: false } }, scales: { x: { beginAtZero: true, ticks: { precision: 0, stepSize: 1 }, grid: { color: 'rgba(97,119,148,.16)' } }, y: { grid: { display: false } } } }),
  }), [JSON.stringify(data.domain_counts)]);

  const ageChartRef = useChart(() => ({
    type: 'bar',
    data: { labels: workforce?.age_breakdown?.map((x) => x.label) || [], datasets: [{ label: 'Respondents', data: workforce?.age_breakdown?.map((x) => x.count) || [], backgroundColor: CHART_COLORS[1] }] },
    options: baseChartOptions({ plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, ticks: { precision: 0 }, grid: { color: 'rgba(97,119,148,.16)' } }, x: { grid: { display: false } } } }),
  }), [JSON.stringify(workforce?.age_breakdown || [])]);

  const genderChartRef = useChart(() => ({
    type: 'doughnut',
    data: { labels: workforce?.gender_breakdown?.map((x) => x.label) || [], datasets: [{ data: workforce?.gender_breakdown?.map((x) => x.count) || [], backgroundColor: CHART_COLORS, borderColor: '#ffffff', borderWidth: 3 }] },
    options: baseChartOptions({ cutout: '64%' }),
  }), [JSON.stringify(workforce?.gender_breakdown || [])]);

  const employmentChartRef = useChart(() => ({
    type: 'bar',
    data: { labels: workforce?.employment_breakdown?.map((x) => x.label) || [], datasets: [{ label: 'Respondents', data: workforce?.employment_breakdown?.map((x) => x.count) || [], backgroundColor: CHART_COLORS[2] }] },
    options: baseChartOptions({ indexAxis: 'y', plugins: { legend: { display: false } }, scales: { x: { beginAtZero: true, ticks: { precision: 0 }, grid: { color: 'rgba(97,119,148,.16)' } }, y: { grid: { display: false } } } }),
  }), [JSON.stringify(workforce?.employment_breakdown || [])]);

  const incomeChartRef = useChart(() => ({
    type: 'bar',
    data: { labels: workforce?.income_breakdown?.map((x) => x.label) || [], datasets: [{ label: 'Respondents', data: workforce?.income_breakdown?.map((x) => x.count) || [], backgroundColor: CHART_COLORS[3] }] },
    options: baseChartOptions({ plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true, ticks: { precision: 0 }, grid: { color: 'rgba(97,119,148,.16)' } }, x: { grid: { display: false } } } }),
  }), [JSON.stringify(workforce?.income_breakdown || [])]);

  const rankingPreview = data.ranking.slice(0, 4);

  return (
    <div className="react-page admin-workspace">
      <section className="hero-banner compact admin-hero pro-hero">
        <div>
          <span className="eyebrow">{data.is_researcher ? 'Research analytics' : 'Administrative insight'}</span>
          <h1>{data.title}</h1>
          <p className="lead">{data.subtitle}</p>
          <div className="hero-actions">
            <a className="btn primary" href={data.submissions_href}>View all submissions</a>
            {data.is_researcher ? <button className="btn light" type="button" onClick={() => setShowCoordinatorPanel(true)}>View course coordinators</button> : null}
            <a className="btn" href={data.heatmap_href}>Open heatmap</a>
            <a className="btn" href={data.infographic_href}>Open infographic</a>
            <a className="btn" href={data.courses_href}>Manage courses</a>
            {data.is_researcher && data.notification_settings_href ? <a className="btn" href={data.notification_settings_href}>Email notification settings</a> : null}
          </div>
        </div>
        <HeroVisual src={data.heroImage} alt={`${data.title} badge`} fallback={data.is_researcher ? "🧪" : "📈"} />
      </section>

      {showCoordinatorPanel ? <CoordinatorModal accounts={data.admin_accounts || []} onClose={() => setShowCoordinatorPanel(false)} /> : null}

      <section className="metric-grid dashboard-metrics">
        {data.user_counts.map((item) => <MetricCard key={item.user_type} label={`${item.user_type} users`} value={item.c} />)}
        <MetricCard label="Course coordinators" value={(data.admin_accounts || []).length} />
        <MetricCard label="Subject mappings" value={data.mapping_count} />
        <MetricCard label="Student checklists" value={data.checklist_count} />
      </section>

      <section className="dashboard-feature-grid">
        <ChartCard title="Registered users by role" canvasRef={roleChartRef} height="short" page="admin" exportKey="registered_users" courseCode="po_honours" />
        <ChartCard title="Submission mix" canvasRef={submissionChartRef} height="short" page="admin" exportKey="submission_mix" courseCode="po_honours" />
        <ChartCard title="Submission activity over time" canvasRef={timelineChartRef} page="admin" exportKey="submission_timeline" courseCode="po_honours" />
      </section>

      <section className="dashboard-analytics-grid">
        <ChartCard title="Employability dimensions across groups" canvasRef={dimensionChartRef} height="tall" page="admin" exportKey="employability_dimensions" courseCode="po_honours" />
        <ChartCard title="Course mean activity across phases" canvasRef={heatmapMeanRef} height="short" page="admin" exportKey="course_mean_activity" courseCode="po_honours" />
        <ChartCard title="Submission count by form type" canvasRef={formCountRef} page="admin" exportKey="form_submission_counts" courseCode="po_honours" />
        {data.is_researcher ? <ChartCard title="Course coordinators by domain" canvasRef={domainChartRef} height="tall" page="admin" exportKey="coordinators_by_domain" courseCode="po_honours" /> : null}
        <ChartCard title="Combined dimension strength" canvasRef={dimensionGapRef} page="admin" exportKey="combined_dimension_strength" courseCode="po_honours" />
        <article className="card elevated hoverable chart-card ranking-card">
          <div className="chart-card-head"><h3>Top ranked dimensions</h3><ExportButtons page="admin" part="top_ranked_dimensions" courseCode="po_honours" compact /></div>
          <ol className="ranking-list big">
            {rankingPreview.map((item) => <li key={item.key}><span>{item.title}</span><strong>{item.combined}</strong></li>)}
          </ol>
        </article>
      </section>

      {data.is_researcher ? (
        <section className="researcher-demographic-section">
          <div className="section-title-block">
            <span className="eyebrow dark">Researcher-only demographic analytics</span>
            <h2>Demographic summary deep-dive</h2>
            <p>Extra charts help researchers review industry respondent age, gender, employment and income patterns at a glance.</p>
          </div>
          {workforce ? (
            <div className="dashboard-demographic-grid">
              <ChartCard title="Age range distribution" canvasRef={ageChartRef} height="short" />
              <ChartCard title="Gender distribution" canvasRef={genderChartRef} height="short" />
              <ChartCard title="Employment status" canvasRef={employmentChartRef} height="short" />
              <ChartCard title="Income range distribution" canvasRef={incomeChartRef} height="short" />
            </div>
          ) : <article className="card elevated"><p>No industry workforce data is available yet.</p></article>}
        </section>
      ) : null}

      <section className="dashboard-bottom-grid">
        <article className="card elevated hoverable shared-output-card">
          <div>
            <span className="eyebrow dark">Shared outputs</span>
            <h3>Course evidence outputs</h3>
            <p className="muted">Fast access to the two main shared artefacts used by stakeholders.</p>
          </div>
          <div className="stack-actions compact-actions output-actions-row">
            <a className="action-tile interactive" href={data.heatmap_href}><strong>Heatmap</strong><span>Review mapping activity by year level and phase.</span></a>
            <a className="action-tile interactive" href={data.infographic_href}><strong>Infographic</strong><span>Open the course summary for stakeholders and participants.</span></a>
          </div>
        </article>
        <WorkforceSummaryCard workforce={data.workforce} page="admin" courseCode="po_honours" />
      </section>
    </div>
  );
}

function CoordinatorModal({ accounts, onClose }) {
  return (
    <div className="modal-backdrop" role="dialog" aria-modal="true">
      <div className="modal-card coordinator-modal">
        <div className="modal-head">
          <div>
            <span className="eyebrow dark">Researcher access</span>
            <h2>Course coordinator accounts</h2>
            <p className="muted">Passwords are stored securely by the system, so the original plain text password cannot be displayed.</p>
          </div>
          <button className="btn small" type="button" onClick={onClose}>Close</button>
        </div>
        <div className="table-scroll">
          <table className="data-table polished-table coordinator-table">
            <thead><tr><th>User name</th><th>Password</th><th>Domain</th><th>Created</th></tr></thead>
            <tbody>
              {accounts.length ? accounts.map((account) => (
                <tr key={`${account.username}-${account.created_at}`}>
                  <td><strong>{account.username}</strong></td>
                  <td><span className="password-pill">Protected / not viewable</span></td>
                  <td>{account.domain || 'Unspecified'}</td>
                  <td>{account.created_at || 'Not available'}</td>
                </tr>
              )) : <tr><td colSpan="4">No course coordinator accounts are available yet.</td></tr>}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

function MetricCard({ label, value }) {
  return <article className="metric-card interactive"><span>{label}</span><strong>{value}</strong></article>;
}

function BreakdownList({ title, items }) {
  return (
    <div className="summary-block">
      <h4>{title}</h4>
      <ul className="summary-breakdown-list">
        {items.map((item) => (
          <li key={item.label}>
            <span>{item.label}</span>
            <strong>{item.count} · {item.percentage_display}</strong>
          </li>
        ))}
      </ul>
    </div>
  );
}

function WorkforceSummaryCard({ workforce, page = 'admin', courseCode = 'po_honours' }) {
  return (
    <article className="card elevated hoverable">
      <div className="chart-card-head"><h3>Demographic summary</h3><ExportButtons page={page} part="workforce_summary" courseCode={courseCode} compact /></div>
      {workforce ? (
        <div className="summary-panel">
          <div className="summary-overview-row">
            <div className="mini-metric"><span>Industry respondents</span><strong>{workforce.count}</strong></div>
            <div className="mini-metric"><span>Mean age</span><strong>{workforce.mean_age_display}</strong></div>
            <div className="mini-metric"><span>Mean income</span><strong>{workforce.mean_income_display}</strong></div>
          </div>
          <div className="summary-breakdown-grid">
            <BreakdownList title="Age ranges" items={workforce.age_breakdown} />
            <BreakdownList title="Gender" items={workforce.gender_breakdown} />
            <BreakdownList title="Employment status" items={workforce.employment_breakdown} />
            <BreakdownList title="Income ranges" items={workforce.income_breakdown} />
          </div>
        </div>
      ) : <p>No industry workforce data is available yet.</p>}
    </article>
  );
}

function HeatmapPage(data) {
  const courseMean = [data.course_mean.industry_awareness, data.course_mean.self_awareness, data.course_mean.practice, data.course_mean.signals];
  const courseOptions = data.course_options || [];
  const selectedCourse = data.course_code || 'po_honours';
  const handleCourseChange = (event) => {
    const nextCourse = event.target.value;
    if (nextCourse && nextCourse !== selectedCourse) {
      window.location.href = `/heatmap?course_code=${encodeURIComponent(nextCourse)}`;
    }
  };
  return (
    <div className="react-page">
      <section className="hero-banner compact heatmap-hero">
        <div>
          <span className="eyebrow">Course-level subject mapping</span>
          <h1>{data.title}</h1>
          <p className="lead">{data.subtitle}</p>
          <div className="course-switcher glass-panel">
            <label htmlFor="heatmap-course-select">
              <span>Choose course</span>
              <select id="heatmap-course-select" value={selectedCourse} onChange={handleCourseChange}>
                {courseOptions.map((course) => (
                  <option key={course.code} value={course.code}>{course.name}</option>
                ))}
              </select>
            </label>
            <div className="switcher-note">The heatmap updates automatically when a different course is selected.</div>
          </div>
        </div>
        <HeroVisual src={data.heroImage} alt="Course heatmap visual" fallback="🗺️" />
      </section>
      <section className="card-grid two heatmap-summary-grid">
        <article className="card elevated hoverable">
          <div className="chart-card-head"><h2>{data.course_name}</h2><ExportButtons page="heatmap" part="course_means" courseCode={data.course_code} compact /></div>
          <p className="muted">Course means across all mapped subjects for the selected course.</p>
          <div className="mini-metric-grid">
            {['PC1 Industry','PC1 Self','Phase 2 Practice','Phase 3 Signals'].map((label, index) => (
              <div className="mini-metric" key={label}><span>{label}</span><strong>{courseMean[index]}</strong></div>
            ))}
          </div>
        </article>
        <article className="card elevated hoverable">
          <div className="chart-card-head"><h2>Activity levels</h2><ExportButtons page="heatmap" part="activity_levels" courseCode={data.course_code} compact /></div>
          <ul className="list-plain compact">
            {data.legend.map((item) => <li key={item.phase}><strong>{item.phase}:</strong> {item.range}</li>)}
          </ul>
        </article>
      </section>
      {data.year_summaries.length ? data.year_summaries.map((year) => (
        <section className="card elevated heatmap-card" key={year.year_level}>
          <div className="section-heading-row heatmap-year-head">
            <h2>Year {year.year_level}</h2>
            <div className="section-actions">
              <ExportButtons page="heatmap" part={`year_${year.year_level}`} courseCode={data.course_code} compact />
              <div className="tag">Subjects mapped: {year.count}</div>
            </div>
          </div>
          <div className="table-scroll">
            <table className="data-table polished-table heatmap-table">
              <thead><tr><th>Subject</th><th>PC Phase 1 Industry</th><th>PC Phase 1 Self</th><th>Phase 2 Practice</th><th>Phase 3 Signals</th></tr></thead>
              <tbody>
                {year.rows.map((row) => (
                  <tr key={`${year.year_level}-${row.id}`}>
                    <td>{row.subject_code}</td>
                    <HeatCell value={row.industry_awareness} phase="industry" />
                    <HeatCell value={row.self_awareness} phase="self" />
                    <HeatCell value={row.practice} phase="practice" />
                    <HeatCell value={row.signals} phase="signals" />
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <p className="muted">Year means — Industry {year.mean_industry_awareness}, Self {year.mean_self_awareness}, Practice {year.mean_practice}, Signals {year.mean_signals}</p>
        </section>
      )) : (
        <section className="card elevated empty-state">
          <h2>No subject mappings yet</h2>
          <p className="muted">This course does not have submitted subject mapping data yet. Choose another course from the dropdown menu or add mappings for this course first.</p>
        </section>
      )}
    </div>
  );
}

function HeatCell({ value, phase }) {
  const classes = ['heat'];
  if (phase === 'industry') {
    if (value <= 2) classes.push('heat-low'); else if (value <= 4) classes.push('heat-mid'); else classes.push('heat-high');
  } else if (phase === 'self' || phase === 'practice') {
    if (value <= 1) classes.push('heat-low'); else if (value <= 2) classes.push('heat-mid'); else classes.push('heat-high');
  } else {
    if (value <= 3) classes.push('heat-low'); else if (value <= 5) classes.push('heat-mid'); else classes.push('heat-high');
  }
  return <td className={classes.join(' ')}>{value}</td>;
}

function InfographicPage(data) {
  const dimChartRef = useChart(() => ({
    type: 'bar',
    data: {
      labels: data.means.map((m) => m.title),
      datasets: [
        { label: 'Faculty', data: data.means.map((m) => m.faculty || 0) },
        { label: 'Industry', data: data.means.map((m) => m.industry || 0) },
        { label: 'Students', data: data.means.map((m) => m.students || 0) },
      ]
    },
    options: baseChartOptions({ scales: { y: { beginAtZero: true, suggestedMax: 5 } } })
  }), [JSON.stringify(data.means)]);

  return (
    <div className="react-page">
      <section className="hero-banner compact">
        <div>
          <span className="eyebrow">Shared course summary</span>
          <h1>{data.title}</h1>
          <p className="lead">{data.subtitle}</p>
        </div>
        <HeroVisual src={data.heroImage} alt="Employability infographic visual" fallback="📚" />
      </section>
      <section className="card-grid two">
        <article className="card elevated hoverable">
          <div className="chart-card-head"><h2>Demographic summary</h2><ExportButtons page="infographic" part="workforce_demographics" courseCode={data.course_code} compact /></div>
          {data.workforce ? (
            <div className="mini-metric-grid">
              <div className="mini-metric"><span>Industry respondents</span><strong>{data.workforce.count}</strong></div>
              <div className="mini-metric"><span>Mean age</span><strong>{data.workforce.mean_age_display}</strong></div>
              <div className="mini-metric"><span>Gender distribution</span><strong>{data.workforce.gender_distribution}</strong></div>
              <div className="mini-metric"><span>Full-time employment</span><strong>{data.workforce.pct_full_time_display}</strong></div>
              <div className="mini-metric"><span>Mean income</span><strong>{data.workforce.mean_income_display}</strong></div>
            </div>
          ) : <p>No industry workforce data is available yet.</p>}
        </article>
        <article className="card elevated hoverable">
          <div className="chart-card-head"><h2>Top ranked dimensions</h2><ExportButtons page="infographic" part="top_ranked_dimensions" courseCode={data.course_code} compact /></div>
          <ol className="ranking-list">
            {data.ranking.map((item, index) => <li key={item.key}><span>{index + 1}. {item.title}</span><strong>{item.combined}</strong></li>)}
          </ol>
        </article>
      </section>
      <ChartCard title="Mean rank – 8 Employability Dimensions" canvasRef={dimChartRef} height="hero" page="infographic" exportKey="dimension_means" courseCode={data.course_code} />
    </div>
  );
}

function mountPage() {
  const navRoot = document.getElementById('nav-root');
  if (navRoot) createRoot(navRoot).render(<Navbar />);
  const pageRoot = document.getElementById('page-root');
  if (!pageRoot || !pageData) return;
  switch (pageData.page) {
    case 'home': createRoot(pageRoot).render(<HomePage {...pageData} />); break;
    case 'dashboard': createRoot(pageRoot).render(<DashboardPage {...pageData} />); break;
    case 'admin': createRoot(pageRoot).render(<AdminPage {...pageData} />); break;
    case 'heatmap': createRoot(pageRoot).render(<HeatmapPage {...pageData} />); break;
    case 'infographic': createRoot(pageRoot).render(<InfographicPage {...pageData} />); break;
    default: break;
  }
}

mountPage();
