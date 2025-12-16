from flask import Flask, render_template, request
import os

from utils.resume_parser import extract_text
from utils.skill_extractor import extract_skills
from utils.ml_model import hybrid_ml_score
from utils.pdf_generator import generate_pdf

app = Flask(__name__)
UPLOAD_FOLDER = "resumes"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        job_desc = request.form["job_desc"]
        files = request.files.getlist("resumes")

        results = []

        for file in files:
            path = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(path)

            resume_text = extract_text(path)
            skills = extract_skills(resume_text)

            scores = hybrid_ml_score(resume_text, job_desc, skills)

            pdf_path = generate_pdf(
                file.filename,
                job_desc,
                skills,
                scores
            )

            results.append({
                "filename": file.filename,
                "scores": scores,
                "skills": skills,
                "pdf": pdf_path
            })

        return render_template("results.html", results=results)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
