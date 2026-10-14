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
        d["registered_user"] = Booking.query.filter_by(trek_id=t.id, status="Booked").count()
        d["total_user"] = Booking.query.filter_by(trek_id=t.id).count()
        d["assigned_treks"] = Trek.query.filter_by(staff_id=staff_id).count()
        d["ongoing_treks"] = Trek.query.filter_by(staff_id=staff_id, status="Start").count()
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

@staff_bp.route('/treks/<int:trek_id>/slots', methods=['PUT'])
@staff_required
def update_slots(trek_id):
    staff_id = get_jwt_identity()
    trek = Trek.query.filter_by(id=trek_id, staff_id=staff_id).first()

    data = request.get_json()
    slots = data.get('available_slots')

    if slots is None or int(slots) < 0:
        return jsonify({"error": "Valid available_slots required"}), 400
    
    if int(slots) > trek.total_slots:
        return jsonify({'error': 'cannot create more than total slots'})
    
    trek.available_slots = int(slots)
    db.session.commit()
    # delete_cache(f"trek:{trek_id}")

    return jsonify({"message": "slots updated successfully", "trek": trek.to_dict()}), 200

@staff_bp.route('/treks/<int:trek_id>/status', methods=['PUT'])
@staff_required
def update_status(trek_id):
    staff_id = get_jwt_identity()
    trek = Trek.query.filter_by(id=trek_id, staff_id=staff_id).first()

    if not trek:
        return jsonify({"error": "Trek not found or not assigned to you"}), 403
    
    data = request.get_json()
    new_status = data.get('status')

    allowed = ['Open', 'Closed','Active', 'Completed']
    if new_status not in allowed:
        return jsonify({'error': f"Status must be in {allowed}"})
    
    if new_status == 'Completed':
        Booking.query.filter_by(trek_id=trek_id, status='Booked').update({
            "status": "Completed"
        })

    trek.status = new_status
    db.session.commit()
    # delete_cache(f"trek:{trek_id}")

    return jsonify({"message": f"Trek status set to {new_status}", "Trek": trek.to_dict()})

