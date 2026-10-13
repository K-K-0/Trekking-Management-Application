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
        status="Active",
    )

    db.session.add(user)
    db.session.commit()

    return jsonify({"Message": "Registeration successful", "user": user.to_dict()}), 201

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    if not email:
        return jsonify({"message": "Email required"})
    if not password:
        return jsonify({"message": "password is required"})
    
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password, password):
        return jsonify({"error": "Invalid email or password"})
    

    if user.status != "Active":
        return jsonify({"message": "User is Blacklisted "})
    
    token = create_access_token(identity=str(user.id), additional_claims={"role": user.role, "name": user.name})

    return jsonify({
        "message": "Login successful",
        "token":   token,
        "user":    user.to_dict(),
    }), 200

@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def me():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User is not exist"})

    return jsonify({"user": user.to_dict()})