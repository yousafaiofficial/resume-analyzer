import os
from flask import current_app


def allowed_file(filename: str) -> bool:
    """Checks if uploaded file has an allowed extension."""
    return (
        '.' in filename and
        filename.rsplit('.', 1)[1].lower()
        in current_app.config['ALLOWED_EXTENSIONS']
    )


def validate_analyze_request(file, job_input: str) -> tuple:
    """
    Validates the incoming analyze request.

    Returns:
        (is_valid: bool, error_message: str)
    """
    if not file or file.filename == '':
        return False, "No resume file uploaded."

    if not allowed_file(file.filename):
        return False, "Invalid file type. Please upload a PDF file."

    if not job_input or len(job_input.strip()) < 2:
        return False, "Please provide a job title or job description."

    if len(job_input.strip()) > 10000:
        return False, "Job description is too long. Please limit to 10,000 characters."

    return True, ""