from flask import Flask, render_template, request
import os
from pypdf import PdfReader

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# Required skills for AIML / Software Internship
skill_keywords = {

    "python": ["python"],

    "java": ["java"],

    "c++": ["c++", "cpp"],

    "machine learning": [
        "machine learning",
        "ml"
    ],

    "artificial intelligence": [
        "artificial intelligence",
        "ai"
    ],

    "deep learning": [
        "deep learning",
        "neural network",
        "cnn",
        "tensorflow",
        "pytorch"
    ],

    "data structures": [
        "data structures",
        "dsa"
    ],

    "algorithms": [
        "algorithm",
        "algorithms"
    ],

    "sql": [
        "sql",
        "mysql"
    ],

    "database": [
        "database",
        "dbms"
    ],

    "html": [
        "html"
    ],

    "css": [
        "css"
    ],

    "javascript": [
        "javascript",
        "js"
    ],

    "flask": [
        "flask"
    ],

    "django": [
        "django"
    ],

    "git": [
        "git",
        "github"
    ],

    "computer networks": [
        "computer networks",
        "networking"
    ],

    "operating systems": [
        "operating system",
        "os"
    ],

    "statistics": [
        "statistics",
        "probability"
    ],

    "cgpa": [
        "9.4",
        "cgpa",
        "gpa"
    ],

    "projects": [
        "project",
        "projects"
    ],

    "certifications": [
        "certificate",
        "certification"
    ]
}



def extract_text(pdf_path):

    text = ""

    reader = PdfReader(pdf_path)

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted


    return text.lower()



def analyze_resume(resume_text):

    matched_skills = []

    missing_skills = []


    for skill, keywords in skill_keywords.items():

        found = False


        for word in keywords:

            if word.lower() in resume_text:

                found = True

                break


        if found:

            matched_skills.append(skill)

        else:

            missing_skills.append(skill)



    total_skills = len(skill_keywords)

    score = (len(matched_skills) / total_skills) * 100


    return round(score, 2), matched_skills, missing_skills





@app.route("/")
def home():

    return render_template("index.html")





@app.route("/analyze", methods=["POST"])
def analyze():


    file = request.files["resume"]


    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )


    file.save(filepath)


    resume_text = extract_text(filepath)


    score, matched, missing = analyze_resume(resume_text)



    return render_template(
        "index.html",
        score=score,
        matched=matched,
        missing=missing
    )





if __name__ == "__main__":

    app.run(debug=True)