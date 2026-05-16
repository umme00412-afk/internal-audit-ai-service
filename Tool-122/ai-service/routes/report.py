from flask import Blueprint, request
from services.groq_client import ask_groq

report_bp = Blueprint("report", __name__)

@report_bp.route("/generate-report", methods=["POST"])
def generate_report():

    data = request.json

    audit_text = data.get("text")

    prompt = f"""
    Generate a professional audit report.

    Audit Data:
    {audit_text}

    Include:
    1. Title
    2. Summary
    3. Risks
    4. Recommendations
    """

    response = ask_groq(prompt)

    return {
        "report": response
    }