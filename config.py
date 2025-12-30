import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-change-in-prod'
    
    # OLD LINE: BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    
    # NEW LINE: Point to the 'app' folder explicitly
    BASE_DIR = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'app')
    
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
    PROCESSED_FOLDER = os.path.join(BASE_DIR, 'static', 'processed')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024 
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'bmp', 'csv', 'json', 'txt'}