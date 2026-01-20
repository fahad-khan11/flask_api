from flask import Flask
from config import Config
from model.model import db
from routes import auth_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)


    with app.app_context():
        db.create_all()

    app.register_blueprint(auth_bp, url_prefix="/api")

    @app.get("/")
    def home():
        return {"status": "ok", "message": "Flask + Postgres API running"}

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
