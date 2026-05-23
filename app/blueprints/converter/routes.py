import os
from flask import Blueprint, request, jsonify, send_file, current_app
from app.blueprints.converter.service import convert_pdf_to_word, ConversionError
from app.utils.file_helpers import allowed_file, generate_unique_filename, cleanup_file

converter_bp = Blueprint("converter", __name__)


@converter_bp.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "pdf-to-word converter"}), 200


@converter_bp.route("/convert", methods=["POST"])
def convert():
    if "file" not in request.files:
        return jsonify({"error": "No file provided. Send a PDF using the 'file' field."}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No file selected."}), 400

    if not allowed_file(file.filename, current_app.config["ALLOWED_EXTENSIONS"]):
        return jsonify({"error": "Invalid file type. Only PDF files are accepted."}), 400

    upload_folder = current_app.config["UPLOAD_FOLDER"]
    output_folder = current_app.config["OUTPUT_FOLDER"]

    pdf_filename = generate_unique_filename(file.filename, "pdf")
    pdf_path = os.path.join(upload_folder, pdf_filename)
    file.save(pdf_path)

    docx_filename = generate_unique_filename(file.filename, "docx")
    docx_path = os.path.join(output_folder, docx_filename)

    try:
        result = convert_pdf_to_word(pdf_path, docx_path)

        return send_file(
            result["output_path"],
            as_attachment=True,
            download_name=docx_filename,
            mimetype="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )

    except ConversionError as e:
        return jsonify({"error": str(e)}), 422

    except Exception as e:
        return jsonify({"error": "An unexpected error occurred.", "detail": str(e)}), 500

    finally:
        cleanup_file(pdf_path)