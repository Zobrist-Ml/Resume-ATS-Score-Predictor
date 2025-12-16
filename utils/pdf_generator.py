from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import os

def bar(c, x, y, label, value):
    c.drawString(x, y + 2, label)
    c.setFillColor(colors.lightgrey)
    c.rect(x + 130, y, 200, 12, fill=1)
    c.setFillColor(colors.green)
    c.rect(x + 130, y, value * 2, 12, fill=1)
    c.setFillColor(colors.black)
    c.drawString(x + 340, y + 2, f"{value}%")

def generate_pdf(filename, job_desc, skills, scores):
    folder = "reports/reports_pdf"
    os.makedirs(folder, exist_ok=True)

    path = os.path.join(
        folder,
        filename.replace(".pdf","").replace(".docx","") + "_ATS_Report.pdf"
    )

    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4

    c.setFont("Helvetica-Bold", 18)
    c.drawString(50, h - 40, "ATS Resume Analysis Report")

    c.setFont("Helvetica", 12)
    c.drawString(50, h - 80, f"Resume: {filename}")
    c.drawString(50, h - 100, f"Target Role: {job_desc[:60]}...")

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, h - 140, f"Final Match Score: {scores['final']}%")

    y = h - 190
    bar(c, 50, y, "TF-IDF Match", scores["tfidf"]); y -= 30
    bar(c, 50, y, "Semantic Match", scores["semantic"]); y -= 30
    bar(c, 50, y, "Skill Match", scores["skill"])

    y -= 40
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Skills Detected:")
    y -= 20

    c.setFont("Helvetica", 11)
    for s in skills:
        c.drawString(70, y, f"- {s}")
        y -= 15

    c.save()
    return path
