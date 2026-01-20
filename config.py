class Config:
    SECRET_KEY = '1234567'
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:1234@localhost:5432/flask_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Add other configuration variables as needed
