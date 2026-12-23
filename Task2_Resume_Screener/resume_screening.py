
from pathlib import Path
import csv
import io
import re

from flask import Flask, render_template_string, send_file
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Project folders
BASE_DIR = Path(__file__).resolve().parent
RESUME_FOLDER = BASE_DIR / "resumes"
RESUME_FOLDER.mkdir(parents=True, exist_ok=True)

# Built-in job profile: no description needs to be entered
JOB_DESCRIPTION = """
Python Developer. Required skills include Python, SQL, Flask,
HTML, CSS, Git, GitHub, Pandas, NumPy, data analysis,
machine learning, problem solving and software development.
"""

SKILLS = [
    "Python", "Java", "C++", "C", "SQL", "HTML", "CSS",
    "JavaScript", "Machine Learning", "Artificial Intelligence",
    "Deep Learning", "Data Analysis", "Data Science",
    "Flask", "Django", "React", "Node.js", "Excel",
    "Power BI", "Tableau", "Git", "GitHub", "AWS",
    "MySQL", "MongoDB", "Pandas", "NumPy", "Scikit-learn",
    "TensorFlow", "NLP", "Communication", "Problem Solving"
]

# Common section headings in resumes
SECTION_HEADINGS = [
    "education",
    "academic qualifications",
    "qualification",
    "experience",
    "work experience",
    "professional experience",
    "projects",
    "skills",
    "technical skills",
    "certifications",
    "achievements",
    "contact",
    "summary",
    "objective",
    "personal details",
    "languages",
    "internships",
]


def extract_text(pdf_path):
    """Extract text from a PDF resume."""
    try:
        reader = PdfReader(str(pdf_path))

        if reader.is_encrypted:
            return ""

        return "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        ).strip()

    except Exception as error:
        print(f"Could not read {pdf_path.name}: {error}")
        return ""


def extract_skills(text):
    """Identify known skills mentioned in a resume."""
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def extract_candidate_name(text, filename):
    """Identify a plausible name or use the PDF filename."""
    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    for line in lines[:5]:
        if (
            len(line) <= 60
            and re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", line)
            and len(line.split()) >= 2
        ):
            return line

    return Path(filename).stem.replace(
        "_", " "
    ).replace("-", " ").title()


def clean_line(line):
    """Clean spacing and common PDF text artifacts."""
    line = re.sub(r"\s+", " ", line).strip()
    line = re.sub(r"^[•●▪◦\-–—]+\s*", "", line)
    return line


def extract_section(text, keywords):
    """
    Extract and clean Education or Experience information.
    Handles headings and details appearing on the same line.
    """
    lines = [
        clean_line(line)
        for line in text.splitlines()
        if clean_line(line)
    ]

    for index, line in enumerate(lines):
        normalized = line.lower().strip(" :")

        matched_keyword = None

        for keyword in keywords:
            if (
                normalized == keyword
                or normalized.startswith(keyword + " ")
                or normalized.startswith(keyword + ":")
            ):
                matched_keyword = keyword
                break

        if not matched_keyword:
            continue

        # Remove the heading from the beginning of the line
        heading_pattern = (
            r"^" + re.escape(matched_keyword) + r"\s*:?\s*"
        )

        first_content = re.sub(
            heading_pattern,
            "",
            line,
            count=1,
            flags=re.IGNORECASE
        ).strip()

        section_parts = []

        if first_content:
            section_parts.append(first_content)

        # Collect the following lines until another section begins
        for next_line in lines[index + 1:index + 7]:
            normalized_next = next_line.lower().strip(" :")

            starts_new_section = any(
                normalized_next == heading
                or normalized_next.startswith(heading + ":")
                or normalized_next.startswith(heading + " ")
                for heading in SECTION_HEADINGS
            )

            if starts_new_section:
                break

            section_parts.append(next_line)

        result = " ".join(section_parts)
        result = re.sub(r"\s+", " ", result).strip()

        if result:
            return result[:300]

    return "Not specified"


def load_resumes():
    """Automatically load PDF resumes from the resumes folder."""
    resumes = []

    for pdf_path in sorted(RESUME_FOLDER.glob("*.pdf")):
        text = extract_text(pdf_path)

        if not text:
            continue

        resumes.append({
            "filename": pdf_path.name,
            "name": extract_candidate_name(
                text, pdf_path.name
            ),
            "text": text,
            "skills": extract_skills(text),
            "education": extract_section(
                text,
                [
                    "education",
                    "academic qualifications",
                    "qualification"
                ]
            ),
            "experience": extract_section(
                text,
                [
                    "professional experience",
                    "work experience",
                    "experience",
                    "internships"
                ]
            )
        })

    return resumes


def analyze_resumes():
    """Rank resumes against the built-in job profile."""
    resumes = load_resumes()

    if not resumes:
        return []

    documents = [JOB_DESCRIPTION] + [
        resume["text"] for resume in resumes
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:
        matrix = vectorizer.fit_transform(documents)

        scores = cosine_similarity(
            matrix[0:1],
            matrix[1:]
        )[0]

    except ValueError:
        scores = [0.0] * len(resumes)

    for resume, score in zip(resumes, scores):
        resume["score"] = float(score) * 100

    return sorted(
        resumes,
        key=lambda item: item["score"],
        reverse=True
    )


# Professional website design
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>Resume Screening AI</title>

<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: "Segoe UI", Arial, sans-serif;
    background: #f3f6fb;
    color: #172033;
}

header {
    background: linear-gradient(120deg, #172554, #2563eb);
    color: white;
    padding: 32px 6%;
}

header h1 {
    margin: 0 0 8px;
    font-size: 30px;
    letter-spacing: 0.2px;
}

header p {
    margin: 0;
    color: #dbeafe;
    font-size: 15px;
}

main {
    max-width: 1450px;
    margin: 30px auto;
    padding: 0 24px;
}

.stats {
    display: grid;
    grid-template-columns: repeat(
        auto-fit, minmax(190px, 1fr)
    );
    gap: 18px;
    margin-bottom: 24px;
}

.stat {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 13px;
    padding: 22px;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.03);
}

.stat span {
    color: #64748b;
    font-size: 14px;
}

.stat strong {
    display: block;
    font-size: 28px;
    margin-top: 9px;
    color: #1d4ed8;
}

.card {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 25px;
    margin-bottom: 24px;
    box-shadow: 0 4px 14px rgba(15, 23, 42, 0.03);
}

.card h2 {
    margin-top: 0;
    margin-bottom: 8px;
    font-size: 22px;
    color: #172554;
}

.muted {
    color: #64748b;
    font-size: 14px;
    line-height: 1.6;
}

.table-wrap {
    width: 100%;
    overflow-x: auto;
    margin-top: 20px;
}

table {
    width: 100%;
    border-collapse: collapse;
    table-layout: auto;
}

th {
    background: #f8fafc;
    color: #475569;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    white-space: nowrap;
}

th, td {
    text-align: left;
    padding: 16px 12px;
    border-bottom: 1px solid #e8edf4;
    vertical-align: top;
}

td {
    font-size: 14px;
    line-height: 1.75;
    overflow-wrap: anywhere;
}

tbody tr:hover {
    background: #fbfdff;
}

th:nth-child(1), td:nth-child(1) {
    min-width: 55px;
}

th:nth-child(2), td:nth-child(2) {
    min-width: 180px;
}

th:nth-child(3), td:nth-child(3) {
    min-width: 105px;
}

th:nth-child(4), td:nth-child(4) {
    min-width: 210px;
}

th:nth-child(5), td:nth-child(5) {
    min-width: 230px;
}

th:nth-child(6), td:nth-child(6) {
    min-width: 270px;
}

.candidate-name {
    font-weight: 700;
    color: #172554;
    font-size: 14px;
}

.filename {
    color: #64748b;
    font-size: 12px;
    display: block;
    margin-top: 3px;
}

.score {
    color: #1d4ed8;
    font-weight: 700;
    white-space: nowrap;
}

.pill {
    display: inline-block;
    background: #e8f1ff;
    color: #1d4ed8;
    padding: 5px 9px;
    border-radius: 20px;
    margin: 2px 3px 4px 0;
    font-size: 12px;
    line-height: 1.4;
    white-space: nowrap;
}

.no-skills {
    color: #94a3b8;
    font-size: 13px;
}

.download {
    display: inline-block;
    background: #2563eb;
    color: white;
    padding: 12px 18px;
    border-radius: 8px;
    text-decoration: none;
    font-size: 14px;
    font-weight: 600;
    margin-top: 20px;
}

.download:hover {
    background: #1d4ed8;
}

.empty {
    background: #f8fafc;
    border: 1px dashed #cbd5e1;
    padding: 22px;
    border-radius: 10px;
    color: #64748b;
    line-height: 1.8;
    overflow-wrap: anywhere;
}

footer {
    text-align: center;
    color: #64748b;
    padding: 22px;
    font-size: 13px;
}

@media (max-width: 700px) {
    header {
        padding: 25px 20px;
    }

    header h1 {
        font-size: 25px;
    }

    main {
        padding: 0 12px;
    }

    .card {
        padding: 17px;
    }
}
</style>
</head>

<body>

<header>
    <h1>Resume Screening AI</h1>
    <p>Intelligent Resume Analysis and Candidate Ranking Dashboard</p>
</header>

<main>

    <section class="stats">
        <div class="stat">
            <span>Total PDF Resumes</span>
            <strong>{{ total }}</strong>
        </div>

        <div class="stat">
            <span>Resumes Analyzed</span>
            <strong>{{ analyzed }}</strong>
        </div>

        <div class="stat">
            <span>Screening Status</span>
            <strong style="font-size:20px">Automatic</strong>
        </div>
    </section>

    <section class="card">
        <h2>Candidate Rankings</h2>

        {% if results %}

        <div class="table-wrap">
            <table>
                <thead>
                    <tr>
                        <th>Rank</th>
                        <th>Candidate</th>
                        <th>Similarity</th>
                        <th>Skills Detected</th>
                        <th>Education</th>
                        <th>Experience</th>
                    </tr>
                </thead>

                <tbody>
                {% for r in results %}
                    <tr>
                        <td><b>#{{ loop.index }}</b></td>

                        <td>
                            <span class="candidate-name">
                                {{ r.name }}
                            </span>
                            <span class="filename">
                                {{ r.filename }}
                            </span>
                        </td>

                        <td>
                            <span class="score">
                                {{ "%.2f"|format(r.score) }}%
                            </span>
                        </td>

                        <td>
                            {% if r.skills %}
                                {% for skill in r.skills %}
                                    <span class="pill">
                                        {{ skill }}
                                    </span>
                                {% endfor %}
                            {% else %}
                                <span class="no-skills">
                                    No listed skills found
                                </span>
                            {% endif %}
                        </td>

                        <td>{{ r.education }}</td>

                        <td>{{ r.experience }}</td>
                    </tr>
                {% endfor %}
                </tbody>
            </table>
        </div>

        <a class="download" href="{{ url_for('download_report') }}">
            Download CSV Report
        </a>

        {% else %}

        <div class="empty">
            <b>No readable PDF resumes found.</b>
            <br>
            Place your PDF files in this folder:
            <br>
            <b>{{ folder }}</b>
        </div>

        {% endif %}

        <p class="muted">
            Similarity measures text matching against the built-in
            Python Developer profile. It is not a probability of
            hiring success; review resumes fairly before making decisions.
        </p>
    </section>

</main>

<footer>
    Resume Screening AI | Internship Project
</footer>

</body>
</html>
"""


@app.route("/")
def home():
    results = analyze_resumes()

    total = len(list(RESUME_FOLDER.glob("*.pdf")))

    return render_template_string(
        HTML,
        results=results,
        total=total,
        analyzed=len(results),
        folder=str(RESUME_FOLDER)
    )


@app.route("/download")
def download_report():
    results = analyze_resumes()

    if not results:
        return "No readable resumes are available to export.", 400

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Rank",
        "Candidate Name",
        "Resume File",
        "Similarity Score (%)",
        "Skills",
        "Education",
        "Experience"
    ])

    for rank, candidate in enumerate(results, start=1):
        writer.writerow([
            rank,
            candidate["name"],
            candidate["filename"],
            round(candidate["score"], 2),
            ", ".join(candidate["skills"]),
            candidate["education"],
            candidate["experience"]
        ])

    file_data = io.BytesIO(
        output.getvalue().encode("utf-8-sig")
    )
    file_data.seek(0)

    return send_file(
        file_data,
        mimetype="text/csv",
        as_attachment=True,
        download_name="candidate_ranking_report.csv"
    )


if __name__ == "__main__":
    app.run(debug=True)
