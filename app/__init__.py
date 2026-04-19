from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO
import os
import gdown

db = SQLAlchemy()
socketio = SocketIO(cors_allowed_origins="*")

MODEL_PATH = "ml_models/surplus_model.pkl"
FILE_ID = "1prqRyJ78kWm5ak1iqJG4Ki3HU8O-JrPv"

def download_model():
    if not os.path.exists(MODEL_PATH):
        os.makedirs("ml_models", exist_ok=True)
        url = f"https://drive.google.com/uc?id={FILE_ID}"
        print("Downloading model...")
        gdown.download(url, MODEL_PATH, quiet=False)
        print("Download complete!")

def create_app():
    app = Flask(__name__)

    download_model()

    app.config.from_object("config.Config")

    db.init_app(app)
    socketio.init_app(app)

    from .routes import main
    app.register_blueprint(main)

    return app