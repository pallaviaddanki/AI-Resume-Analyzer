import matplotlib
matplotlib.use('Agg')

from flask import Flask, render_template, request
import pdfplumber
import spacy
import os
from werkzeug.utils import secure_filename
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt

app = Flask(__name__)

nlp = spacy.load("en_core_web_sm")

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Load skills list
with open("skills.txt") as f:
    skills_list = [skill.strip().lower() for skill in f.readlines()]


def extract_text_from_pdf(file_path):

    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    return text.lower()


def extract_skills(text):

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills


def calculate_similarity(resume_text, job_desc):

    documents = [resume_text, job_desc]

    tfidf = TfidfVectorizer()

    tfidf_matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return int(similarity[0][0] * 100)


def generate_chart(score):

    labels = ["Matched", "Missing"]
    values = [score, 100 - score]

    plt.figure()

    plt.pie(values, labels=labels, autopct="%1.1f%%")

    chart_path = "static/chart.png"

    plt.savefig(chart_path)

    plt.close()

    return chart_path


def generate_suggestions(score, missing_skills):

    suggestions = []

    if score < 40:
        suggestions.append("Your resume is poorly matched with the job description.")

    if score >= 40 and score < 70:
        suggestions.append("Your resume partially matches the job requirements.")

    if score >= 70:
        suggestions.append("Your resume matches the job well.")

    if missing_skills:
        suggestions.append("Consider adding these skills: " + ", ".join(missing_skills))

    suggestions.append("Add more project experience related to the job role.")

    suggestions.append("Include measurable achievements and technologies used.")

    return suggestions


@app.route("/", methods=["GET", "POST"])
def index():

    resume_skills = []
    missing_skills = []
    suggestions = []
    score = 0
    chart = None

    if request.method == "POST":

        job_desc = request.form["job_desc"].lower()

        resume_file = request.files["resume"]

        if resume_file:

            filename = secure_filename(resume_file.filename)

            file_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

            resume_file.save(file_path)

            resume_text = extract_text_from_pdf(file_path)

            resume_skills = extract_skills(resume_text)

            job_skills = extract_skills(job_desc)

            score = calculate_similarity(resume_text, job_desc)

            missing_skills = list(set(job_skills) - set(resume_skills))

            chart = generate_chart(score)

            suggestions = generate_suggestions(score, missing_skills)

    return render_template(
        "index.html",
        resume_skills=resume_skills,
        missing_skills=missing_skills,
        suggestions=suggestions,
        score=score,
        chart=chart
    )


if __name__ == "__main__":
    app.run(debug=True)