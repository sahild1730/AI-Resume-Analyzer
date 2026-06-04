import { useState } from 'react';
import { jsPDF } from 'jspdf';
import './App.css';

function CircleScore({ score, label, color }) {
  const radius = 52;
  const circumference = 2 * Math.PI * radius;
  const dash = (score / 100) * circumference;

  return (
    <div className="circle-score-wrap">
      <svg width="130" height="130" viewBox="0 0 130 130">
        <circle cx="65" cy="65" r={radius} fill="none" stroke="#e8ecf0" strokeWidth="10" />
        <circle
          cx="65" cy="65" r={radius} fill="none"
          stroke={color} strokeWidth="10"
          strokeDasharray={`${dash} ${circumference}`}
          strokeLinecap="round"
          transform="rotate(-90 65 65)"
          style={{ transition: 'stroke-dasharray 1.2s ease' }}
        />
        <text x="65" y="60" textAnchor="middle" fontSize="22" fontWeight="800" fill={color}>{score}%</text>
        <text x="65" y="78" textAnchor="middle" fontSize="10" fill="#94a3b8" fontWeight="600">{label}</text>
      </svg>
    </div>
  );
}

function ScoreBadge({ score }) {
  if (score >= 75) return <span className="badge badge-green">Strong</span>;
  if (score >= 50) return <span className="badge badge-yellow">Average</span>;
  return <span className="badge badge-red">Needs Work</span>;
}

export default function App() {
  const [file, setFile] = useState(null);
  const [jd, setJd] = useState('');
  const [loading, setLoading] = useState(false);
  const [analysis, setAnalysis] = useState(null);
  const [error, setError] = useState(null);
  const [dragOver, setDragOver] = useState(false);

  const scoreColor = (s) => s >= 75 ? '#10b981' : s >= 50 ? '#f59e0b' : '#ef4444';

  const handleFile = (f) => {
    if (f && f.type === 'application/pdf') {
      setFile(f); setError(null); setAnalysis(null);
    } else {
      setError('Please upload a valid PDF file.');
    }
  };

  const handleAnalyze = async () => {
    if (!file) return setError('Please upload a resume first.');
    setLoading(true); setError(null);
    const fd = new FormData();
    fd.append('file', file);
    if (jd.trim()) fd.append('job_description', jd.trim());
    try {
      const res = await fetch('http://localhost:5000/analyze', { method: 'POST', body: fd });
      const data = await res.json();
      if (data.success) setAnalysis(data.analysis);
      else setError(data.error || 'Analysis failed.');
    } catch {
      setError('Cannot reach server. Make sure the backend is running on port 5000.');
    } finally {
      setLoading(false);
    }
  };

  const handleDownload = () => {
    if (!analysis) return;

    const doc = new jsPDF({ unit: 'pt', format: 'a4' });
    const pw = doc.internal.pageSize.getWidth();   // 595
    const ph = doc.internal.pageSize.getHeight();  // 842
    const ml = 45, mr = 45;
    const usable = pw - ml - mr;
    let y = 0;

    const scoreColor = (s) => s >= 75 ? [16,185,129] : s >= 50 ? [245,158,11] : [239,68,68];

    // ── helpers ──────────────────────────────────────────────
    const checkPage = (needed = 20) => {
      if (y + needed > ph - 40) { doc.addPage(); y = 50; }
    };

    const sectionTitle = (title) => {
      checkPage(36);
      // Colored left accent bar
      doc.setFillColor(99, 88, 199);
      doc.rect(ml, y, 4, 28, 'F');
      doc.setFillColor(245, 247, 255);
      doc.rect(ml + 4, y, usable - 4, 28, 'F');
      doc.setFont('helvetica', 'bold');
      doc.setFontSize(11);
      doc.setTextColor(55, 65, 81);
      doc.text(title, ml + 14, y + 18);
      y += 36;
    };

    const row = (label, value, bold = false) => {
      checkPage(18);
      doc.setFont('helvetica', 'bold');
      doc.setFontSize(9);
      doc.setTextColor(107, 114, 128);
      doc.text(label, ml, y);
      doc.setFont('helvetica', bold ? 'bold' : 'normal');
      doc.setTextColor(31, 41, 55);
      const lines = doc.splitTextToSize(String(value), usable - 90);
      doc.text(lines, ml + 90, y);
      y += lines.length * 13 + 4;
    };

    const bulletItem = (text, color = [55,65,81]) => {
      const lines = doc.splitTextToSize(text, usable - 16);
      checkPage(lines.length * 13 + 6);
      doc.setFillColor(...color);
      doc.circle(ml + 5, y - 3, 2.5, 'F');
      doc.setFont('helvetica', 'normal');
      doc.setFontSize(9);
      doc.setTextColor(31, 41, 55);
      doc.text(lines, ml + 14, y);
      y += lines.length * 13 + 5;
    };

    const tagLine = (items, tagColor) => {
      let x = ml;
      const tagH = 14, tagPad = 6, gap = 4;
      const lineH = tagH + gap;
      doc.setFontSize(8);
      items.forEach((item) => {
        const tw = doc.getTextWidth(item) + tagPad * 2;
        if (x + tw > pw - mr) { x = ml; y += lineH; checkPage(lineH); }
        doc.setFillColor(...tagColor);
        doc.roundedRect(x, y - 10, tw, tagH, 3, 3, 'F');
        doc.setTextColor(255, 255, 255);
        doc.setFont('helvetica', 'bold');
        doc.text(item, x + tagPad, y);
        x += tw + gap;
      });
      y += lineH + 2;
    };

    const divider = () => {
      checkPage(14);
      doc.setDrawColor(229, 231, 235);
      doc.line(ml, y, pw - mr, y);
      y += 10;
    };

    // ── HEADER BANNER ─────────────────────────────────────────
    doc.setFillColor(45, 39, 103);
    doc.rect(0, 0, pw, 110, 'F');

    // Accent stripe
    doc.setFillColor(99, 88, 199);
    doc.rect(0, 95, pw, 15, 'F');

    doc.setTextColor(255, 255, 255);
    doc.setFont('helvetica', 'bold');
    doc.setFontSize(22);
    doc.text('AI Resume Analyzer', pw / 2, 42, { align: 'center' });

    doc.setFont('helvetica', 'normal');
    doc.setFontSize(10);
    doc.setTextColor(196, 192, 230);
    doc.text('Professional Resume Analysis Report', pw / 2, 62, { align: 'center' });
    doc.setFontSize(8.5);
    doc.setTextColor(180, 175, 220);
    doc.text(`Generated: ${new Date().toLocaleString()}`, pw / 2, 78, { align: 'center' });

    y = 130;

    // ── SCORE TILES ───────────────────────────────────────────
    const tiles = [
      { label: 'Overall Score', value: analysis.overall_score },
      { label: 'ATS Score',     value: analysis.ats_score },
      ...(analysis.job_match ? [{ label: 'Job Match', value: analysis.job_match.match_score }] : []),
    ];

    const tileW = analysis.job_match ? (usable - 20) / 3 : (usable - 10) / 2;
    const tileH = 72;

    tiles.forEach((tile, idx) => {
      const tx = ml + idx * (tileW + 10);
      const col = scoreColor(tile.value);

      doc.setFillColor(249, 250, 251);
      doc.roundedRect(tx, y, tileW, tileH, 6, 6, 'F');
      doc.setDrawColor(...col);
      doc.setLineWidth(2);
      doc.roundedRect(tx, y, tileW, tileH, 6, 6, 'S');
      doc.setLineWidth(0.5);

      // Score number
      doc.setFont('helvetica', 'bold');
      doc.setFontSize(28);
      doc.setTextColor(...col);
      doc.text(`${tile.value}%`, tx + tileW / 2, y + 36, { align: 'center' });

      // Label
      doc.setFont('helvetica', 'normal');
      doc.setFontSize(9);
      doc.setTextColor(107, 114, 128);
      doc.text(tile.label, tx + tileW / 2, y + 52, { align: 'center' });

      // Badge
      const badge = tile.value >= 75 ? 'Strong' : tile.value >= 50 ? 'Average' : 'Needs Work';
      const badgeCol = tile.value >= 75 ? [209,250,229] : tile.value >= 50 ? [254,243,199] : [254,226,226];
      const badgeTxt = tile.value >= 75 ? [6,95,70] : tile.value >= 50 ? [92,61,0] : [153,27,27];
      const bw = doc.getTextWidth(badge) + 10;
      doc.setFillColor(...badgeCol);
      doc.roundedRect(tx + tileW / 2 - bw / 2, y + 57, bw, 12, 3, 3, 'F');
      doc.setFont('helvetica', 'bold');
      doc.setFontSize(7.5);
      doc.setTextColor(...badgeTxt);
      doc.text(badge, tx + tileW / 2, y + 66, { align: 'center' });
    });

    y += tileH + 20;
    divider();

    // ── CONTACT ───────────────────────────────────────────────
    sectionTitle('Contact Information', '');
    row('Email', analysis.contact.email || '-');
    row('Phone', analysis.contact.phone || '-');
    y += 6;
    divider();

    // ── SKILLS ────────────────────────────────────────────────
    sectionTitle(`Skills  (${analysis.skills_count} detected)`, '');
    if (analysis.skills.length > 0) {
      tagLine(analysis.skills, [79, 70, 229]);
    } else {
      doc.setFont('helvetica', 'italic');
      doc.setFontSize(9);
      doc.setTextColor(156, 163, 175);
      doc.text('No skills detected', ml, y);
      y += 16;
    }
    y += 4;
    divider();

    // ── EXPERIENCE ────────────────────────────────────────────
    sectionTitle(`Work Experience  (${analysis.experience_count} entries)`, '');
    if (analysis.experience.length > 0) {
      analysis.experience.forEach((e) => {
        checkPage(30);
        doc.setFont('helvetica', 'bold');
        doc.setFontSize(9.5);
        doc.setTextColor(31, 41, 55);
        const titleLines = doc.splitTextToSize(e.title, usable - 14);
        doc.text(titleLines, ml + 10, y);
        y += titleLines.length * 13;
        doc.setFont('helvetica', 'normal');
        doc.setFontSize(8.5);
        doc.setTextColor(99, 102, 241);
        doc.text(e.duration, ml + 10, y);
        y += 16;
      });
    } else {
      doc.setFont('helvetica', 'italic');
      doc.setFontSize(9);
      doc.setTextColor(156, 163, 175);
      doc.text('No experience detected', ml, y);
      y += 16;
    }
    divider();

    // ── EDUCATION ─────────────────────────────────────────────
    sectionTitle('Education', '');
    if (analysis.education.length > 0) {
      analysis.education.forEach((e) => {
        checkPage(20);
        bulletItem(e.degree, [16, 185, 129]);
      });
    } else {
      doc.setFont('helvetica', 'italic');
      doc.setFontSize(9);
      doc.setTextColor(156, 163, 175);
      doc.text('No education found', ml, y);
      y += 16;
    }
    y += 4;
    divider();

    // ── JD MATCH ──────────────────────────────────────────────
    if (analysis.job_match) {
      sectionTitle('Job Description Match', '');
      row('Match Score', `${analysis.job_match.match_score}%`, true);
      y += 4;

      if (analysis.job_match.matched_keywords.length) {
        doc.setFont('helvetica', 'bold');
        doc.setFontSize(9);
        doc.setTextColor(6, 95, 70);
        doc.text('Matched Keywords', ml, y);
        y += 14;
        tagLine(analysis.job_match.matched_keywords, [16, 185, 129]);
        y += 4;
      }
      if (analysis.job_match.missing_keywords.length) {
        checkPage(30);
        doc.setFont('helvetica', 'bold');
        doc.setFontSize(9);
        doc.setTextColor(153, 27, 27);
        doc.text('Missing Keywords', ml, y);
        y += 14;
        tagLine(analysis.job_match.missing_keywords, [239, 68, 68]);
        y += 4;
      }
      divider();
    }

    // ── SUGGESTIONS ───────────────────────────────────────────
    sectionTitle('Suggestions for Improvement', '');
    analysis.suggestions.forEach((s, i) => {
      // Strip emoji characters that jsPDF can't render
      const clean = s.replace(/[\u{1F000}-\u{1FFFF}]|[\u2600-\u27FF]|[\u{1F300}-\u{1F9FF}]/gu, '').trim();
      const lines = doc.splitTextToSize(`${i + 1}.  ${clean}`, usable - 10);
      checkPage(lines.length * 13 + 8);
      doc.setFont('helvetica', 'normal');
      doc.setFontSize(9);
      doc.setTextColor(31, 41, 55);
      doc.text(lines, ml + 4, y);
      y += lines.length * 13 + 7;
    });

    // ── FOOTER on every page ──────────────────────────────────
    const totalPages = doc.getNumberOfPages();
    for (let p = 1; p <= totalPages; p++) {
      doc.setPage(p);
      doc.setFillColor(245, 247, 255);
      doc.rect(0, ph - 28, pw, 28, 'F');
      doc.setFont('helvetica', 'normal');
      doc.setFontSize(8);
      doc.setTextColor(156, 163, 175);
      doc.text('AI Resume Analyzer  |  Powered by React + Flask', ml, ph - 12);
      doc.text(`Page ${p} of ${totalPages}`, pw - mr, ph - 12, { align: 'right' });
    }

    doc.save(`resume-report-${Date.now()}.pdf`);
  };

  return (
    <div className="page">
      {/* ── HERO ── */}
      <header className="hero">
        <div className="hero-pill">✦ Powered by Advanced AI</div>
        <h1 className="hero-title">
          Elevate Your<br />
          <span className="hero-gradient">Career Path</span>
        </h1>
        <p className="hero-sub">
          Match your resume directly with job descriptions. Get instant feedback on skills, improvements, and match probability.
        </p>
        <div className="hero-features">
          <div className="hero-feature-pill">
            <span className="hero-feature-icon hero-feature-icon--red">🎯</span>
            <span>Precision Match</span>
          </div>
          <div className="hero-feature-pill">
            <span className="hero-feature-icon hero-feature-icon--orange">⚡</span>
            <span>Instant Feedback</span>
          </div>
        </div>
      </header>

      <main className="content">
        {/* ── INPUT CARD ── */}
        <div className="card input-card">
          {/* Upload */}
          <div className="field">
            <label className="field-label">
              <span className="field-icon">📄</span> Resume
              <span className="field-required">PDF required</span>
            </label>
            <div
              className={`dropzone ${dragOver ? 'dragover' : ''} ${file ? 'has-file' : ''}`}
              onDragOver={(e) => { e.preventDefault(); setDragOver(true); }}
              onDragLeave={() => setDragOver(false)}
              onDrop={(e) => { e.preventDefault(); setDragOver(false); handleFile(e.dataTransfer.files[0]); }}
              onClick={() => document.getElementById('pdf-input').click()}
            >
              <input id="pdf-input" type="file" accept=".pdf" hidden onChange={(e) => handleFile(e.target.files[0])} />
              {file ? (
                <div className="file-preview">
                  <span className="file-icon-big">📋</span>
                  <div>
                    <div className="file-name">{file.name}</div>
                    <div className="file-size">{(file.size / 1024).toFixed(1)} KB · PDF</div>
                  </div>
                  <button className="file-remove" onClick={(e) => { e.stopPropagation(); setFile(null); setAnalysis(null); }}>✕</button>
                </div>
              ) : (
                <div className="dropzone-idle">
                  <div className="drop-icon">☁️</div>
                  <div className="drop-text">Drag & drop or <span className="drop-link">browse</span></div>
                  <div className="drop-hint">PDF up to 10 MB</div>
                </div>
              )}
            </div>
          </div>

          {/* JD */}
          <div className="field">
            <label className="field-label">
              <span className="field-icon">💼</span> Job Description
              <span className="field-optional">Optional — enables match score</span>
            </label>
            <div className="textarea-wrap">
              <textarea
                className="jd-input"
                rows={5}
                placeholder="Paste the job description here…"
                value={jd}
                onChange={(e) => setJd(e.target.value)}
              />
              {jd && (
                <div className="textarea-footer">
                  <span>{jd.trim().split(/\s+/).length} words</span>
                  <button className="clear-jd" onClick={() => setJd('')}>Clear</button>
                </div>
              )}
            </div>
          </div>

          {/* CTA */}
          <button className="cta-btn" onClick={handleAnalyze} disabled={!file || loading}>
            {loading
              ? <><span className="spin" />Analyzing…</>
              : <>{jd.trim() ? '🎯 Analyze + Job Match' : '🔍 Analyze Resume'}</>
            }
          </button>

          {error && <div className="error-msg">⚠️ {error}</div>}
        </div>

        {/* ── RESULTS ── */}
        {analysis && (
          <div className="results-area">
            {/* Header */}
            <div className="results-topbar">
              <div>
                <h2 className="results-title">Analysis Results</h2>
                <p className="results-sub">Here's how your resume performs</p>
              </div>
              <button className="dl-btn" onClick={handleDownload}>
                <span>⬇</span> Download Report
              </button>
            </div>

            {/* Score row */}
            <div className={`score-row ${analysis.job_match ? 'three' : ''}`}>
              <div className="score-tile">
                <CircleScore score={analysis.overall_score} label="Overall" color={scoreColor(analysis.overall_score)} />
                <ScoreBadge score={analysis.overall_score} />
                <p className="score-tile-label">Overall Score</p>
              </div>
              <div className="score-tile">
                <CircleScore score={analysis.ats_score} label="ATS" color={scoreColor(analysis.ats_score)} />
                <ScoreBadge score={analysis.ats_score} />
                <p className="score-tile-label">ATS Compatibility</p>
              </div>
              {analysis.job_match && (
                <div className="score-tile score-tile-accent">
                  <CircleScore score={analysis.job_match.match_score} label="Match" color={scoreColor(analysis.job_match.match_score)} />
                  <ScoreBadge score={analysis.job_match.match_score} />
                  <p className="score-tile-label">Job Match</p>
                </div>
              )}
            </div>

            {/* JD Match breakdown */}
            {analysis.job_match && (
              <div className="card jd-card">
                <h3 className="section-title">🎯 Job Description Match</h3>
                <div className="jd-cols">
                  <div className="jd-col">
                    <div className="jd-col-head green-head">
                      ✅ Matched
                      <span className="jd-pill green-pill">{analysis.job_match.matched_keywords.length}</span>
                    </div>
                    <div className="tag-wrap">
                      {analysis.job_match.matched_keywords.length > 0
                        ? analysis.job_match.matched_keywords.map((k, i) => <span key={i} className="tag tag-green">{k}</span>)
                        : <span className="no-data">None matched</span>}
                    </div>
                  </div>
                  <div className="jd-divider" />
                  <div className="jd-col">
                    <div className="jd-col-head red-head">
                      ❌ Missing
                      <span className="jd-pill red-pill">{analysis.job_match.missing_keywords.length}</span>
                    </div>
                    <div className="tag-wrap">
                      {analysis.job_match.missing_keywords.length > 0
                        ? analysis.job_match.missing_keywords.map((k, i) => <span key={i} className="tag tag-red">{k}</span>)
                        : <span className="no-data">🎉 No missing keywords!</span>}
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Info grid */}
            <div className="info-grid">
              {/* Contact */}
              <div className="card info-tile">
                <div className="tile-header">
                  <span className="tile-icon" style={{ background: '#ede9fe' }}>📧</span>
                  <h4>Contact</h4>
                </div>
                {analysis.contact.email
                  ? <div className="contact-row"><span className="check">✓</span>{analysis.contact.email}</div>
                  : <div className="no-data">No email found</div>}
                {analysis.contact.phone
                  ? <div className="contact-row"><span className="check">✓</span>{analysis.contact.phone}</div>
                  : <div className="no-data">No phone found</div>}
              </div>

              {/* Skills */}
              <div className="card info-tile skills-tile">
                <div className="tile-header">
                  <span className="tile-icon" style={{ background: '#dbeafe' }}>🛠️</span>
                  <h4>Skills <span className="count-pill">{analysis.skills_count}</span></h4>
                </div>
                {analysis.skills.length > 0
                  ? <div className="tag-wrap">{analysis.skills.slice(0, 20).map((s, i) => <span key={i} className="tag tag-blue">{s}</span>)}{analysis.skills.length > 20 && <span className="tag tag-grey">+{analysis.skills.length - 20}</span>}</div>
                  : <div className="no-data">No skills detected</div>}
              </div>

              {/* Experience */}
              <div className="card info-tile">
                <div className="tile-header">
                  <span className="tile-icon" style={{ background: '#dcfce7' }}>💼</span>
                  <h4>Experience <span className="count-pill">{analysis.experience_count}</span></h4>
                </div>
                {analysis.experience.length > 0
                  ? analysis.experience.map((e, i) => (
                    <div key={i} className="exp-row">
                      <div className="exp-dot" />
                      <div>
                        <div className="exp-title">{e.title}</div>
                        <div className="exp-date">📅 {e.duration}</div>
                      </div>
                    </div>
                  ))
                  : <div className="no-data">No experience detected</div>}
              </div>

              {/* Education */}
              <div className="card info-tile">
                <div className="tile-header">
                  <span className="tile-icon" style={{ background: '#fef9c3' }}>🎓</span>
                  <h4>Education</h4>
                </div>
                {analysis.education.length > 0
                  ? analysis.education.map((e, i) => (
                    <div key={i} className="edu-row">
                      <div className="edu-dot" />
                      <div className="edu-degree">{e.degree}</div>
                    </div>
                  ))
                  : <div className="no-data">No education found</div>}
              </div>
            </div>

            {/* Suggestions */}
            <div className="card suggestions-card">
              <h3 className="section-title">💡 Suggestions for Improvement</h3>
              <div className="suggestions-list">
                {analysis.suggestions.map((s, i) => (
                  <div key={i} className="suggestion-row">
                    <span className="suggestion-num">{i + 1}</span>
                    <span>{s}</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}
      </main>

      <footer className="footer">Built with React + Flask · AI-Powered Resume Analysis</footer>
    </div>
  );
}
