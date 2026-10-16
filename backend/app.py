from flask import Flask
from flask_jwt_extended import JWTManager
from werkzeug.security import generate_password_hash
# from flask_mail import Mail
from database import db
from flask_cors import CORS
from model.user import User
from routes.admin import admin_bp
from routes.auth import auth_bp
from routes.staff import staff_bp
from routes.treks import trek_bp
from routes.users import user_bp
# from mail import mail


def create_app():
    app = Flask(__name__)

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    app.config['JWT_SECRET_KEY'] = '1234'
    app.config['JWT_TOKEN_LOCATION'] = ['headers']
    app.config['JWT_HEADER_NAME'] = 'Authorization'
    app.config['JWT_HEADER_TYPE'] = 'Bearer'

    app.config['MAIL_SERVER'] = 'smtp.gmail.com'
    app.config['MAIL_PORT'] = 587
    app.config['MAIL_USE_TLS'] = True
    app.config['MAIL_USERNAME'] = 'your_email@gmail.com'
    app.config['MAIL_PASSWORD'] = 'your_app_password'
    app.config['MAIL_DEFAULT_SENDER'] = 'your_email@gmail.com'

    app.config["broker_url"] = "redis://localhost:6379/0"
    app.config["result_backend"] = "redis://localhost:6379/0"

    db.init_app(app)
    jwt = JWTManager(app)
    CORS(app, resources={r"/*": {"origins": "http://localhost:5173"}})

    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")
    app.register_blueprint(staff_bp, url_prefix="/api/staff")
    app.register_blueprint(trek_bp, url_prefix="/api/trek")
    app.register_blueprint(user_bp, url_prefix="/api/user")

    return app

def db_setup(app):
    with app.app_context():
        db.create_all()
        admin = User.query.filter_by(role="admin").first()
        if not admin:
            admin = User(
                name="admin",
                email="admin@gmail.com",
                password=generate_password_hash("admin"),
                role="admin",
                status="Active"
            )
            db.session.add(admin)
            db.session.commit()


if __name__ == "__main__":
    app = create_app()
    db_setup(app)
    app.run(debug=True)
