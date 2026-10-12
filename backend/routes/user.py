from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity
from werkzeug.security import generate_password_hash

from database import db
from model.trek import Trek
from model.user import User
from model.booking import Booking
from service.decorators import user_required

import os
# from flask import send_file

user_bp = Blueprint('user', __name__)

@user_bp.route('/dashboard', methods=['GET'])
@user_required
def dashboard():
    user_id = get_jwt_identity()
    bookings = Booking.query.filter_by(user_id=user_id).all()

    return jsonify({
        "bookings": [b.to_dict() for b in bookings],
        "total_bookings": len(bookings),
        "active": sum(1 for b in bookings if b.status == 'Booked'),
        "Completed": sum(1 for b in bookings if b.status == 'Completed'),
        "Cancelled": sum(1 for b in bookings if b.status == 'Cancelled'),
    }), 201

@user_bp.route('/profile', methods=['GET'])
@user_required
def profile():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    return jsonify({
        "user": user.to_dict()
    })

@user_bp.route('/profile', methods=["PUT"])
@user_required
def update_profile():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    data = request.get_json()

    if "name" in data:
        user.name = data['name']
    if "email" in data:
        user.email = data['email']
    if data.get('password'):
        user.password = generate_password_hash(data['password'])

    db.session.commit()
    return jsonify({"message": "profile updated successfully ", "User": user.to_dict()})

@user_bp.route('/history', methods=['GET'])
@user_required
def history():
    user_id = get_jwt_identity()
    bookings = Booking.query.filter_by(user_id=user_id).all()
    result = [b.to_dict() for b in bookings]
    return jsonify(result)
