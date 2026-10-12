from flask import request, Blueprint, jsonify
from werkzeug.security import check_password_hash, generate_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from database import db
from model.user import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    print("register hitted")
    data = request.get_json()

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    existed = User.query.filter_by(email=email).first()
    if existed:
        return jsonify({"error": "Email is already registered"}), 401
    
    user = User(
        name=name,
        email=email,
        password=generate_password_hash(password),
        role="user",
        status="active",
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"Message": "Registeration successful", "user": user.to_dict()}), 201
