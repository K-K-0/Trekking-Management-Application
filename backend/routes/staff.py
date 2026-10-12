from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity
# from service.redis import delete_cache
from database import db
from model.trek import Trek
from model.booking import Booking
from service.decorators import staff_required

staff_bp = Blueprint('staff', __name__)

@staff_bp.route('/dashboard', methods=["GET"])
@staff_required
def dashboard():
    staff_id = get_jwt_identity()
    treks = Trek.query.filter_by(staff_id=staff_id).all()

    result = []
    for t in treks:
        d = t.to_dict()
        d["registered_user"] = Booking.query.filter_by(tred_id=t.id, status="Booked").count()
        result.append(d)
    return jsonify(result), 200

@staff_bp.route('/treks/<int:trek_id>/participants', methods=['GET'])
@staff_required
def get_participants(trek_id):
    staff_id = get_jwt_identity()
    trek  = Trek.query.filter_by(id=trek_id, staff_id=staff_id).first()

    if not trek:
        return jsonify({"error": "Trek not found or not assigned to you"}), 403
    
    bookings = Booking.query.filter_by(trek_id=trek_id, status='Booked').all()
    return jsonify({'bookings': [b.to_dict() for b in bookings]})