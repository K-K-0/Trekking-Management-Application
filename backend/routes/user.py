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

@user_bp.route('/book/<int:trek_id>', methods=["POST"])
@user_required
def book(trek_id):
    user_id = get_jwt_identity()
    trek = Trek.query.get_or_404(trek_id)

    if trek.status != "Open":
        return jsonify({'error': f"Trek is {trek.status}. booking is only allowed on Open Treks"}), 400
    
    if trek.available_slots <= 0:
        return jsonify({'error': "No slots available for booking"}), 400
    
    existing = Booking.query.filter_by(user_id=user_id, trek_id=trek_id).filter(trek.status != 'Cancelled').first()
    if existing:
        return jsonify({'error': "You have already booked this trek"}), 400
    
    booking = Booking(
        user_id=user_id,
        trek_id=trek_id,
        status='Booked'
    )

    trek.available_slots -= 1
    db.session.add(booking)
    db.session.commit()

    return jsonify({'message': 'Trek booked successfully', 'Booking': booking.to_dict()})

@user_bp.route('/cancel/<int:booking_id>', methods=['PUT'])
@user_required
def cancel_booking(booking_id):
    user_id = get_jwt_identity()
    booking = Booking.query.filter_by(id=booking_id, user_id=user_id).first_or_404()

    if booking.status != 'Booked':
        return jsonify({'error': "only active booking can be cancelled"})
    
    booking.status = 'Cancelled'
    booking.treks.available_slots += 1
    db.session.commit()

    return jsonify({'message': 'Booking cancelled successfully', "booking": booking.to_dict()}), 200

# @user_bp.route("/export-history", methods=["POST"])
# @user_required
# def export_history():

#     user_id = get_jwt_identity()

#     from celery_jobs.export_job import export_booking_history
#     task = export_booking_history.delay(user_id)

#     return jsonify({
#         "message": "Export Started",
#         "task_id": task.id
#     }), 202

# @user_bp.route('/download-history', methods=['GET'])
# @user_required
# def download_history():
    
#     user_id = get_jwt_identity()

#     filename = f"exports/booking_history_{user_id}.csv"
#     if not user_id:
#         return "no user id"

#     if not os.path.exists(filename):

#         return jsonify({
#             "error": "Export file not found. Generate export first."
#         }), 404

#     return send_file(
#         filename,
#         as_attachment=True
#     )