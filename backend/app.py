from flask import Flask, request, jsonify
from flask_cors import CORS
import pdfplumber
import re
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ─────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def extract_text_from_pdf(pdf_path):
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""
    except Exception as e:
        print(f"PDF error: {e}")
    return text


# ─────────────────────────────────────────
# CONTACT
# ─────────────────────────────────────────

def extract_email(text):
    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    matches = re.findall(pattern, text)
    return matches[0] if matches else None


def extract_phone(text):
    pattern = r'(\+?\d{1,3}[\s.-]?)?(\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4})'
    matches = re.findall(pattern, text)
    if matches:
        prefix, number = matches[0]
        return (prefix + number).strip()
    return None


# ─────────────────────────────────────────
# SKILLS
# ─────────────────────────────────────────

SKILL_KEYWORDS = [
    'Python', 'Java', 'JavaScript', 'TypeScript', 'C++', 'C#', 'Ruby', 'PHP',
    'Swift', 'Kotlin', 'Go', 'Rust', 'Scala', 'R', 'MATLAB', 'Dart',
    'React', 'Angular', 'Vue', 'Vue.js', 'Svelte', 'Next.js', 'jQuery',
    'HTML', 'HTML5', 'CSS', 'CSS3', 'SASS', 'Bootstrap', 'Tailwind', 'Material-UI',
    'Node.js', 'Express', 'Django', 'Flask', 'FastAPI', 'Spring', 'Spring Boot',
    'ASP.NET', 'Laravel', 'Nest.js',
    'SQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'Cassandra', 'DynamoDB',
    'SQLite', 'Oracle', 'Elasticsearch', 'Firebase', 'Neo4j',
    'AWS', 'Azure', 'GCP', 'Google Cloud', 'Docker', 'Kubernetes', 'Jenkins',
    'CI/CD', 'Git', 'GitHub', 'GitLab', 'Terraform', 'Ansible', 'Nginx',
    'Machine Learning', 'Deep Learning', 'AI', 'Artificial Intelligence',
    'TensorFlow', 'PyTorch', 'Keras', 'Scikit-learn', 'Pandas', 'NumPy',
    'NLP', 'Computer Vision', 'OpenCV', 'LangChain', 'FAISS',
    'Android', 'iOS', 'React Native', 'Flutter',
    'REST API', 'RESTful', 'GraphQL', 'Microservices', 'Agile', 'Scrum', 'DevOps',
    'Jest', 'PyTest', 'Selenium', 'Cypress', 'JUnit',
    'Linux', 'Unix', 'Bash', 'PowerShell', 'VS Code',
    'Figma', 'Adobe XD', 'UI/UX',
    'Blockchain', 'Web3', 'Firebase', 'Vercel', 'Heroku',
]


def extract_skills(text):
    text_lower = text.lower()
    found, seen = [], set()
    for skill in SKILL_KEYWORDS:
        if skill.lower() in text_lower and skill.lower() not in seen:
            found.append(skill)
            seen.add(skill.lower())
    return found


# ─────────────────────────────────────────
# EXPERIENCE
# ─────────────────────────────────────────

JOB_KEYWORDS = [
    'engineer', 'developer', 'programmer', 'architect', 'manager',
    'designer', 'analyst', 'consultant', 'specialist', 'lead', 'senior',
    'junior', 'intern', 'director', 'scientist', 'researcher',
    'coordinator', 'administrator', 'associate', 'assistant', 'executive',
    'founder', 'co-founder', 'cto', 'ceo', 'vp', 'head of',
    # Additional common titles
    'sde', 'swe', 'dev', 'tech', 'technician', 'officer', 'trainee',
    'apprentice', 'fellow', 'staff', 'principal', 'product', 'data',
    'full stack', 'fullstack', 'front end', 'frontend', 'back end', 'backend',
    'devops', 'cloud', 'security', 'qa', 'tester', 'scrum', 'agile',
]

# Words that look like job titles but are actually education-related
EDUCATION_NOISE = [
    'b.tech', 'b.e.', 'bachelor', 'master', 'm.tech', 'phd', 'ph.d',
    'b.sc', 'm.sc', 'diploma', 'higher secondary', 'high school',
    'university', 'college', 'school', 'institute', 'cgpa', 'gpa',
    'percentage', 'expected', 'graduation',
]

# Broader section header matching (accepts any line whose lowercase contains one of these)
EXP_SECTION_KEYWORDS = [
    'work experience', 'professional experience', 'employment history',
    'work history', 'career history', 'internship experience',
    'experience', 'internships', 'employment',
]

EXP_END_KEYWORDS = [
    'education', 'academic', 'qualification', 'projects', 'project',
    'skills', 'certifications', 'certification', 'achievements', 'awards',
    'publications', 'languages', 'interests', 'hobbies', 'references',
    'extra-curricular', 'extracurricular', 'volunteer', 'activities',
]


def extract_experience(text):
    lines = text.split('\n')

    # Find experience section boundaries using substring matching
    exp_start, exp_end = None, None

    for i, line in enumerate(lines):
        ll = line.lower().strip()
        # Skip very long lines — section headers are short
        if len(ll) > 60:
            continue
        if exp_start is None:
            if any(kw in ll for kw in EXP_SECTION_KEYWORDS):
                exp_start = i + 1
                continue
        if exp_start is not None and exp_end is None:
            if any(kw in ll for kw in EXP_END_KEYWORDS):
                exp_end = i
                break

    if exp_start is None:
        # Fallback: scan full text for job title + date patterns
        return _extract_experience_fallback(lines)

    section_lines = lines[exp_start: exp_end if exp_end else len(lines)]

    return _parse_experience_lines(section_lines)


def _extract_experience_fallback(lines):
    """Scan the whole resume for lines that look like job titles with dates."""
    experiences = []
    seen_titles = set()

    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or len(stripped) > 120:
            continue
        ll = stripped.lower()

        # Skip education noise
        if any(noise in ll for noise in EDUCATION_NOISE):
            continue

        has_job_kw = any(kw in ll for kw in JOB_KEYWORDS)
        if not has_job_kw:
            continue

        # Also require a year nearby to avoid false positives
        ctx_lines = lines[i: min(i + 5, len(lines))]
        ctx = ' '.join(ctx_lines)
        years = re.findall(r'20\d{2}', ctx)
        if not years:
            continue

        title_key = ll[:40]
        if title_key in seen_titles:
            continue
        seen_titles.add(title_key)

        duration = _parse_duration(ctx)
        experiences.append({
            'title': stripped,
            'duration': duration if duration else 'Date not specified',
        })

        if len(experiences) >= 5:
            break

    return experiences


def _parse_experience_lines(section_lines):
    def is_company_or_date_line(line):
        ll = line.lower()
        has_date = bool(re.search(r'\d{4}', line))
        has_company_words = any(w in ll for w in [
            'pvt', 'ltd', 'llc', 'inc', 'corp', 'technologies', 'solutions',
            'systems', 'services', 'company', 'group', 'consulting', 'labs',
        ])
        return has_date or has_company_words

    experiences = []
    i = 0
    while i < len(section_lines):
        line = section_lines[i].strip()
        if not line:
            i += 1
            continue

        ll = line.lower()

        # Skip lines that are clearly education content
        if any(noise in ll for noise in EDUCATION_NOISE):
            i += 1
            continue

        # Check if line looks like a job title
        has_job_kw = any(kw in ll for kw in JOB_KEYWORDS)
        if has_job_kw:
            # Gather context: current line + next 4 lines
            ctx_lines = section_lines[i: min(i + 5, len(section_lines))]
            ctx = ' '.join(ctx_lines)
            duration = _parse_duration(ctx)

            experiences.append({
                'title': line,
                'duration': duration if duration else 'Date not specified',
            })

        i += 1

    # If no job-keyword titles found, treat non-empty non-date lines as titles
    if not experiences:
        i = 0
        while i < len(section_lines):
            line = section_lines[i].strip()
            if not line:
                i += 1
                continue
            ll = line.lower()
            if any(noise in ll for noise in EDUCATION_NOISE):
                i += 1
                continue
            # Accept any reasonably short line that isn't purely a date/bullet
            if len(line) > 5 and not re.match(r'^[\•\-\*\d]', line):
                ctx_lines = section_lines[i: min(i + 5, len(section_lines))]
                ctx = ' '.join(ctx_lines)
                duration = _parse_duration(ctx)
                experiences.append({
                    'title': line,
                    'duration': duration if duration else 'Date not specified',
                })
            i += 1

    return experiences[:5]


def _parse_duration(context):
    # Month YYYY – Month YYYY
    m = re.search(
        r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[\s.,]+(\d{4})'
        r'\s*[-–—to]+\s*'
        r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[\s.,]+(\d{4}|Present|Current|Now)',
        context, re.IGNORECASE)
    if m:
        return f"{m.group(1)} {m.group(2)} – {m.group(3)} {m.group(4)}"

    # Month YYYY – Present
    m = re.search(
        r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*[\s.,]+(\d{4})'
        r'\s*[-–—to]+\s*(Present|Current|Now)',
        context, re.IGNORECASE)
    if m:
        return f"{m.group(1)} {m.group(2)} – {m.group(3)}"

    # YYYY – YYYY / Present
    m = re.search(r'(\d{4})\s*[-–—to]+\s*(\d{4}|Present|Current|Now)', context, re.IGNORECASE)
    if m:
        return f"{m.group(1)} – {m.group(2)}"

    # Two bare years close together
    years = re.findall(r'20\d{2}', context)
    if len(years) >= 2:
        return f"{years[0]} – {years[1]}"
    if len(years) == 1:
        return f"{years[0]} – Present"

    return None  # no date found


# ─────────────────────────────────────────
# EDUCATION
# ─────────────────────────────────────────

def extract_education(text):
    lines = text.split('\n')

    # Find education section boundaries
    edu_start, edu_end = None, None
    section_headers = ['education', 'academic background', 'qualifications', 'academic profile']
    end_headers = [
        'experience', 'work history', 'employment', 'projects',
        'skills', 'certifications', 'achievements', 'awards',
        'publications', 'personal projects', 'internship',
    ]

    for i, line in enumerate(lines):
        ll = line.lower().strip()
        if edu_start is None and any(ll == h or ll.startswith(h) for h in section_headers):
            edu_start = i + 1
            continue
        if edu_start is not None and edu_end is None:
            if any(ll == h or ll.startswith(h) for h in end_headers):
                edu_end = i
                break

    if edu_start is None:
        # Fallback: search whole text
        edu_lines = lines
    else:
        edu_lines = lines[edu_start: edu_end if edu_end else len(lines)]

    edu_text = '\n'.join(edu_lines)

    entries = []
    seen = set()

    # ── Degree patterns ──
    # Each tuple: (regex, label_prefix)
    patterns = [
        (r'B\.?Tech\.?\s+(?:in\s+)?([A-Za-z][A-Za-z\s&/]+?)(?:\s+CGPA|\s+GPA|\s+Expected|\s+Sep|\s+Jun|\s+Jan|\s+\d{4}|\n|$)', 'B.Tech'),
        (r'B\.?E\.?\s+(?:in\s+)?([A-Za-z][A-Za-z\s&/]+?)(?:\s+CGPA|\s+GPA|\s+Expected|\s+\d{4}|\n|$)', 'B.E.'),
        (r'Bachelor(?:\'s|s)?\s+(?:of\s+)?(?:Science|Arts|Engineering|Technology|Computer\s+Applications?)?\s*(?:in\s+)?([A-Za-z][A-Za-z\s&/]+?)(?:\s+CGPA|\s+GPA|\s+Expected|\s+\d{4}|\n|$)', "Bachelor's"),
        (r'B\.?Sc?\.?\s+(?:in\s+)?([A-Za-z][A-Za-z\s&/]+?)(?:\s+CGPA|\s+GPA|\s+\d{4}|\n|$)', 'B.Sc'),
        (r'M\.?Tech\.?\s+(?:in\s+)?([A-Za-z][A-Za-z\s&/]+?)(?:\s+CGPA|\s+GPA|\s+\d{4}|\n|$)', 'M.Tech'),
        (r'Master(?:\'s|s)?\s+(?:of\s+)?(?:Science|Arts|Engineering|Technology)?\s*(?:in\s+)?([A-Za-z][A-Za-z\s&/]+?)(?:\s+CGPA|\s+GPA|\s+\d{4}|\n|$)', "Master's"),
        (r'M\.?Sc?\.?\s+(?:in\s+)?([A-Za-z][A-Za-z\s&/]+?)(?:\s+CGPA|\s+GPA|\s+\d{4}|\n|$)', 'M.Sc'),
        (r'Ph\.?D\.?\s+(?:in\s+)?([A-Za-z][A-Za-z\s&/]+?)(?:\s+CGPA|\s+GPA|\s+\d{4}|\n|$)', 'PhD'),
        (r'Diploma\s+(?:in\s+)?([A-Za-z][A-Za-z\s&/]+?)(?:\s+CGPA|\s+GPA|\s+\d{4}|\n|$)', 'Diploma'),
    ]

    for pattern, label in patterns:
        for m in re.finditer(pattern, edu_text, re.IGNORECASE):
            field = m.group(1).strip().rstrip('.,; ')
            # Clean up trailing noise words
            field = re.sub(r'\s+(Expected|and|with|from|at)$', '', field, flags=re.IGNORECASE).strip()
            if not field or len(field) < 3:
                continue
            key = field.lower()
            if key in seen:
                continue
            seen.add(key)

            # Try to find university/college name near this match (next 3 lines)
            match_line_idx = edu_text[:m.start()].count('\n')
            nearby = edu_lines[match_line_idx: match_line_idx + 4]
            university = ''
            for nl in nearby:
                if any(w in nl.lower() for w in ['university', 'college', 'institute', 'school', 'academy']):
                    university = nl.strip()
                    break

            # Try to find dates near this match
            ctx = ' '.join(nearby)
            date_m = re.search(
                r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4})'
                r'\s*[-–—]\s*'
                r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}|\d{4})',
                ctx, re.IGNORECASE
            )
            if not date_m:
                date_m = re.search(r'(\d{4})\s*[-–—]\s*(\d{4})', ctx)
            dates = f" ({date_m.group(1)} – {date_m.group(2)})" if date_m else ''

            degree_str = f"{label} in {field}"
            if university:
                degree_str += f" — {university}"
            degree_str += dates

            entries.append({'degree': degree_str, 'field': field})

    # ── Higher Secondary ──
    if re.search(r'higher secondary|12th|hsc|pu college|pre.?university', edu_text, re.IGNORECASE):
        if 'higher secondary' not in seen:
            seen.add('higher secondary')
            # Try to find school name + percentage
            hs_m = re.search(r'(?:higher secondary|12th|hsc)[^\n]*\n([^\n]+)', edu_text, re.IGNORECASE)
            school = hs_m.group(1).strip() if hs_m else ''
            pct_m = re.search(r'Percentage[:\s]*([\d.]+\s*%?)', edu_text, re.IGNORECASE)
            pct = f" — {pct_m.group(1)}%" if pct_m else ''
            yr_m = re.search(r'(\d{4})\s*[-–—]\s*(\d{4})', edu_text)
            yr = f" ({yr_m.group(1)} – {yr_m.group(2)})" if yr_m else ''
            label_str = 'Higher Secondary (12th)'
            if school:
                label_str += f" — {school}"
            label_str += pct + yr
            entries.append({'degree': label_str, 'field': 'Higher Secondary'})

    # ── Secondary / 10th ──
    if re.search(r'secondary school|10th|sslc|matriculation', edu_text, re.IGNORECASE):
        if 'secondary school' not in seen:
            seen.add('secondary school')
            entries.append({'degree': 'Secondary School (10th)', 'field': 'Secondary School'})

    return entries[:5]


# ─────────────────────────────────────────
# SCORING
# ─────────────────────────────────────────

def calculate_ats_score(text, skills, experience, education):
    score = 0

    # Contact (15 pts)
    if extract_email(text):
        score += 8
    if extract_phone(text):
        score += 7

    # Skills (25 pts)
    if len(skills) >= 20:
        score += 25
    elif len(skills) >= 13:
        score += 20
    elif len(skills) >= 8:
        score += 14
    elif len(skills) >= 4:
        score += 9
    elif len(skills) >= 1:
        score += 5

    # Experience (35 pts)
    if len(experience) >= 4:
        score += 35
    elif len(experience) == 3:
        score += 27
    elif len(experience) == 2:
        score += 18
    elif len(experience) == 1:
        score += 10

    # Education (25 pts)
    if len(education) >= 2:
        score += 25
    elif len(education) == 1:
        score += 15

    return min(score, 100)


def calculate_overall_score(text, skills, experience, education):
    score = 0

    # Contact (10 pts)
    if extract_email(text):
        score += 5
    if extract_phone(text):
        score += 5

    # Skills (20 pts)
    if len(skills) >= 20:
        score += 20
    elif len(skills) >= 15:
        score += 17
    elif len(skills) >= 10:
        score += 13
    elif len(skills) >= 5:
        score += 9
    elif len(skills) >= 1:
        score += 5

    # Experience (30 pts)
    if len(experience) >= 4:
        score += 30
    elif len(experience) == 3:
        score += 24
    elif len(experience) == 2:
        score += 17
    elif len(experience) == 1:
        score += 10

    # Education (15 pts)
    if len(education) >= 2:
        score += 15
    elif len(education) == 1:
        score += 9

    # Action verbs (10 pts)
    action_verbs = [
        'developed', 'created', 'managed', 'led', 'designed', 'implemented',
        'achieved', 'built', 'improved', 'increased', 'reduced', 'optimized',
        'deployed', 'automated', 'engineered', 'launched', 'streamlined',
        'delivered', 'coordinated', 'executed',
    ]
    verb_count = sum(1 for v in action_verbs if v in text.lower())
    if verb_count >= 8:
        score += 10
    elif verb_count >= 5:
        score += 7
    elif verb_count >= 3:
        score += 5
    elif verb_count >= 1:
        score += 2

    # Quantifiable achievements (8 pts)
    quant = len(re.findall(r'\d+\s*%|\d+\s*\+|\d+x|\$\d+', text))
    if quant >= 5:
        score += 8
    elif quant >= 3:
        score += 6
    elif quant >= 1:
        score += 3

    # Word count / depth (7 pts)
    wc = len(text.split())
    if wc >= 600:
        score += 7
    elif wc >= 400:
        score += 5
    elif wc >= 200:
        score += 3

    return min(score, 100)


# ─────────────────────────────────────────
# SUGGESTIONS
# ─────────────────────────────────────────

def generate_suggestions(text, skills, experience, education, ats_score):
    suggestions = []

    if not extract_email(text):
        suggestions.append("❌ Add a professional email address")
    if not extract_phone(text):
        suggestions.append("❌ Include a contact phone number")

    if len(skills) == 0:
        suggestions.append("⚠️ No technical skills detected — add a Skills section")
    elif len(skills) < 5:
        suggestions.append(f"⚠️ Only {len(skills)} skills found — aim for 10–15 relevant skills")
    elif len(skills) < 10:
        suggestions.append("💡 Add 3–5 more skills to strengthen your profile")

    if len(experience) == 0:
        suggestions.append("❌ Add work experience or internships")
    elif len(experience) == 1:
        suggestions.append("⚠️ Add more experience entries (internships and projects count)")

    if len(education) == 0:
        suggestions.append("⚠️ Add your educational background")

    action_verbs = [
        'developed', 'created', 'managed', 'led', 'designed', 'implemented',
        'achieved', 'built', 'improved', 'increased', 'reduced', 'optimized',
    ]
    if sum(1 for v in action_verbs if v in text.lower()) < 3:
        suggestions.append("💡 Use more action verbs: developed, built, led, optimized…")

    if not re.search(r'\d+\s*%|\d+\+|\d+x', text):
        suggestions.append("💡 Add quantifiable achievements (e.g., 'Improved speed by 40%')")

    if ats_score < 60:
        suggestions.append("⚠️ Low ATS score — add structured sections (Skills, Experience, Education)")
    elif ats_score < 80:
        suggestions.append("💡 Boost ATS score by adding more relevant keywords and sections")

    if not suggestions:
        suggestions.append("✅ Great resume! Keep it updated with new skills and experiences")

    return suggestions[:8]


# ─────────────────────────────────────────
# JOB DESCRIPTION MATCHING
# ─────────────────────────────────────────

JD_KEYWORD_LIST = [
    'Python', 'Java', 'JavaScript', 'TypeScript', 'C++', 'C#', 'Ruby', 'PHP',
    'Swift', 'Kotlin', 'Go', 'Rust', 'Scala', 'R', 'MATLAB', 'Dart',
    'React', 'Angular', 'Vue', 'Next.js', 'jQuery', 'Svelte',
    'HTML', 'CSS', 'SASS', 'Bootstrap', 'Tailwind', 'Material-UI',
    'Node.js', 'Express', 'Django', 'Flask', 'FastAPI', 'Spring', 'Spring Boot',
    'ASP.NET', 'Laravel', 'Nest.js',
    'SQL', 'MySQL', 'PostgreSQL', 'MongoDB', 'Redis', 'DynamoDB',
    'SQLite', 'Oracle', 'Elasticsearch', 'Firebase', 'Cassandra',
    'AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes', 'Jenkins', 'CI/CD',
    'Git', 'GitHub', 'GitLab', 'Terraform', 'Linux',
    'Machine Learning', 'Deep Learning', 'AI', 'TensorFlow', 'PyTorch',
    'Keras', 'Scikit-learn', 'Pandas', 'NumPy', 'NLP', 'Computer Vision',
    'OpenCV', 'LangChain', 'FAISS', 'Hugging Face', 'OpenAI',
    'Android', 'iOS', 'React Native', 'Flutter',
    'REST API', 'GraphQL', 'Microservices', 'Agile', 'Scrum', 'DevOps',
    'OOP', 'Data Structures', 'Algorithms', 'System Design',
    'Jest', 'PyTest', 'Selenium', 'Cypress',
    'Figma', 'Jira', 'Linux', 'Bash',
    'Communication', 'Leadership', 'Teamwork', 'Problem Solving',
    'Collaboration', 'Analytical', 'Project Management',
]


def extract_jd_keywords(jd_text):
    jd_lower = jd_text.lower()
    found = set()
    for kw in JD_KEYWORD_LIST:
        if kw.lower() in jd_lower:
            found.add(kw)
    return list(found)


def calculate_job_match(resume_skills, resume_text, jd_keywords):
    if not jd_keywords:
        return None
    resume_lower = resume_text.lower()
    skills_lower = {s.lower() for s in resume_skills}
    matched, missing = [], []
    for kw in jd_keywords:
        if kw.lower() in skills_lower or kw.lower() in resume_lower:
            matched.append(kw)
        else:
            missing.append(kw)
    total = len(jd_keywords)
    return {
        'match_score': round(len(matched) / total * 100) if total else 0,
        'matched_keywords': sorted(matched),
        'missing_keywords': sorted(missing),
        'total_jd_keywords': total,
    }


# ─────────────────────────────────────────
# MAIN ANALYZER
# ─────────────────────────────────────────

def analyze_resume(text):
    email = extract_email(text)
    phone = extract_phone(text)
    skills = extract_skills(text)
    experience = extract_experience(text)
    education = extract_education(text)

    print(f"\n=== RESUME DEBUG ===")
    print(f"Email: {email} | Phone: {phone}")
    print(f"Skills ({len(skills)}): {skills}")
    print(f"Experience ({len(experience)}): {[e['title'] for e in experience]}")
    print(f"Education ({len(education)}): {[e['degree'] for e in education]}")

    ats_score = calculate_ats_score(text, skills, experience, education)
    overall_score = calculate_overall_score(text, skills, experience, education)

    print(f"Scores → Overall: {overall_score}  ATS: {ats_score}\n")

    suggestions = generate_suggestions(text, skills, experience, education, ats_score)

    return {
        'overall_score': overall_score,
        'ats_score': ats_score,
        'contact': {'email': email, 'phone': phone},
        'skills': skills,
        'skills_count': len(skills),
        'experience': experience,
        'experience_count': len(experience),
        'education': education,
        'suggestions': suggestions,
    }


# ─────────────────────────────────────────
# ROUTES
# ─────────────────────────────────────────

@app.route('/')
def home():
    return jsonify({'message': 'AI Resume Analyzer API', 'version': '2.0'})


@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400

        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only PDF files are allowed'}), 400

        job_description = request.form.get('job_description', '').strip()

        filename = f"resume_{datetime.now().strftime('%Y%m%d_%H%M%S%f')}.pdf"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)

        text = extract_text_from_pdf(filepath)
        os.remove(filepath)

        if not text or len(text.strip()) < 50:
            return jsonify({'error': 'Could not extract text — ensure the PDF has selectable text'}), 400

        analysis = analyze_resume(text)

        if job_description:
            jd_keywords = extract_jd_keywords(job_description)
            analysis['job_match'] = calculate_job_match(analysis['skills'], text, jd_keywords)
        else:
            analysis['job_match'] = None

        return jsonify({'success': True, 'analysis': analysis})

    except Exception as e:
        print(f"Server error: {e}")
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
