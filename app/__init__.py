from flask import Flask
from config import Config
import os

def create_app(config_class=Config):
    # Initialize Flask (Defaults to looking inside the 'app' folder)
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Ensure upload directories exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    os.makedirs(app.config['PROCESSED_FOLDER'], exist_ok=True)

    from .routes import main
    app.register_blueprint(main)

    return app