import os
import uuid

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    flash,
    url_for
)

from werkzeug.utils import secure_filename

from config import Config
from models import db, ResumeAnalysis

from utils.pdf_reader import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from utils.ats_scorer import calculate_ats_score
from utils.job_matcher import match_resume_with_job
from utils.ai_analyzer import analyze_resume


##################################################
# FLASK
##################################################

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {"pdf"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


##################################################
# DATABASE
##################################################

with app.app_context():
    db.create_all()


##################################################
# HELPERS
##################################################

def allowed_file(filename):

    return "." in filename and \
           filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


##################################################
# HOME
##################################################

@app.route("/")
def home():

    history = ResumeAnalysis.query.order_by(
        ResumeAnalysis.id.desc()
    ).all()

    total = len(history)

    if total > 0:

        average = round(
            sum(x.ats_score for x in history) / total,
            1
        )

        highest = max(
            x.ats_score for x in history
        )

    else:

        average = 0
        highest = 0

    return render_template(

    "index.html",

    history=history,

    total=total,

    average=average,

    highest=highest

)
##################################################
# ANALYZE
##################################################

@app.route("/analyze", methods=["POST"])
def analyze():

    if "resume" not in request.files:

        flash("Resume file missing.")
        return redirect("/")

    file = request.files["resume"]

    if file.filename == "":

        flash("Please select PDF.")
        return redirect("/")

    if not allowed_file(file.filename):

        flash("Only PDF allowed.")
        return redirect("/")

    filename = str(uuid.uuid4()) + ".pdf"

    path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        secure_filename(filename)
    )

    file.save(path)

    ##################################################
    # READ PDF
    ##################################################

    resume_text = extract_text_from_pdf(path)

    ##################################################
    # JOB DESCRIPTION
    ##################################################

    job_description = request.form.get(
        "job_description",
        ""
    )

    ##################################################
    # SKILLS
    ##################################################

    skills = extract_skills(resume_text)

    ##################################################
    # ATS
    ##################################################

    ats_score = calculate_ats_score(
        resume_text,
        job_description
    )

    ##################################################
    # MATCH
    ##################################################

    match = match_resume_with_job(
        resume_text,
        job_description
    )

    ##################################################
    # AI ANALYSIS
    ##################################################

    ai_result = analyze_resume(
        resume_text,
        job_description
    )
    print("AI RESULT:", ai_result)
    print("TYPE:", type(ai_result))

    ##################################################
    # SAVE DATABASE
    ##################################################

    row = ResumeAnalysis(

        filename=filename,

        ats_score=ats_score,

        extracted_skills=", ".join(skills),

        matched_skills=", ".join(match["matched"]),

        missing_skills=", ".join(match["missing"]),

        summary=ai_result["summary"],

        strengths=ai_result["strengths"],

        weaknesses=ai_result["weaknesses"],

        suggestions=ai_result["suggestions"]

    )

    db.session.add(row)
    db.session.commit()

    ##################################################
    # RESULT
    ##################################################

    return render_template(

        "result.html",

        ats_score=ats_score,

        skills=skills,

        matched=match["matched"],

        missing=match["missing"],

        summary=ai_result["summary"],

        strengths=ai_result["strengths"],

        weaknesses=ai_result["weaknesses"],

        suggestions=ai_result["suggestions"]

    )


##################################################
# HISTORY
##################################################

@app.route("/history")
def history():

    rows = ResumeAnalysis.query.order_by(
        ResumeAnalysis.id.desc()
    ).all()

    return render_template(
        "history.html",
        rows=rows
    )


##################################################
# DELETE
##################################################

@app.route("/delete/<int:id>")
def delete(id):

    row = ResumeAnalysis.query.get_or_404(id)

    db.session.delete(row)

    db.session.commit()

    flash("Deleted.")

    return redirect(url_for("history"))


##################################################
# RUN
##################################################

if __name__ == "__main__":

    app.run(
        debug=True
    )