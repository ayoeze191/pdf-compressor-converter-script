import os
from flask import Flask
from app.config import config


def create_app(config_name: str = "default") -> Flask:
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Ensure upload and output folders exist
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)
    os.makedirs(app.config["OUTPUT_FOLDER"], exist_ok=True)

    # Register blueprints
    from app.blueprints.converter import converter_bp
    app.register_blueprint(converter_bp, url_prefix="/api/converter")

    return app