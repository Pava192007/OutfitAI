import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

basedir = Path(__file__).resolve().parent


class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-outfitai')
    use_sqlite = os.getenv('USE_SQLITE', 'true').lower() in {'1', 'true', 'yes'}
    if use_sqlite:
        SQLALCHEMY_DATABASE_URI = f"sqlite:///{basedir / 'instance' / 'outfitai.db'}"
    else:
        SQLALCHEMY_DATABASE_URI = os.getenv('DATABASE_URL') or f"sqlite:///{basedir / 'instance' / 'outfitai.db'}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    UPLOAD_FOLDER = os.getenv('UPLOAD_FOLDER', str(basedir / 'static' / 'uploads'))
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}
    WTF_CSRF_ENABLED = True
