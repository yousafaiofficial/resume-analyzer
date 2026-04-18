import os
import uuid
import logging
from flask import Blueprint, request, jsonify, render_template, current_app
from werkzeug.utils import secure_filename

from app.analyzer.pdf_parser import PDFParser
from app.analyzer.scorer import ResumeScorer
from app.utils.validators import validate_analyze_request

logger = logging.getLogger(__name__)

main = Blueprint('main', __name__)

# Initialize components once — not per request
pdf_parser = PDFParser()
scorer = ResumeScorer()


@main.route('/')
def index():
    """Serves the main frontend page."""
    return render_template('index.html')


@main.route('/analyze', methods=['POST'])
def analyze():
    """
    Main API endpoint.

    Accepts:
        - resume: PDF file (multipart/form-data)
        - job_input: Job title or job description (string)
        - input_type: 'title' or 'description'

    Returns:
        JSON with match score, skills analysis
    """
    temp_path = None

    try:
        # Extract inputs
        file = request.files.get('resume')
        job_input = request.form.get('job_input', '').strip()
        input_type = request.form.get('input_type', 'description').strip()

        # Validate inputs
        is_valid, error_msg = validate_analyze_request(file, job_input)
        if not is_valid:
            return jsonify({"error": error_msg}), 400

        # Save PDF to uploads folder with unique name
        filename = secure_filename(file.filename)
        unique_name = f"{uuid.uuid4().hex}_{filename}"
        temp_path = os.path.join(current_app.config['UPLOAD_FOLDER'], unique_name)
        file.save(temp_path)

        # Extract text from PDF
        resume_text = pdf_parser.extract_text(temp_path)

        # Run scoring pipeline
        result = scorer.score(
            resume_text=resume_text,
            job_input=job_input,
            input_type=input_type
        )

        return jsonify({
            "success": True,
            "data": result
        }), 200

    except ValueError as e:
        logger.warning(f"Validation error: {str(e)}")
        return jsonify({"error": str(e)}), 400

    except Exception as e:
        logger.error(f"Unexpected error during analysis: {str(e)}")
        return jsonify({"error": "An unexpected error occurred. Please try again."}), 500

    finally:
        # Always clean up temp file
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
            logger.info(f"Cleaned up temp file: {temp_path}")


@main.route('/health', methods=['GET'])
def health():
    """
    Health check endpoint.
    Useful for deployment monitoring.
    """
    return jsonify({
        "status": "healthy",
        "version": "1.0.0"
    }), 200