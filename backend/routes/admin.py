from flask import Blueprint, request, jsonify
from flask_jwt_extended import get_jwt_identity
from werkzeug.security import generate_password_hash

from database import db
from model.trek import Trek
from model.user import User
from model.booking import Booking
from service.decorators import admin_required

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/dashboard", methods=["GET"])
@admin_required
def dashboard():
    return jsonify({
        "Total treks": Trek.query.count(),
        "Total users": User.query.filter_by(role="user").count(),
        "Total Staff": User.query.filter_by(role="staff").count(),
        "Total Bookings": Booking.query.count()
    })

@admin_bp.route('/treks', methods=["GET"])
@admin_required
def get_treks():
    treks = Trek.query.all()
    result = [trek.to_dict() for trek in treks]
    return jsonify(result), 201

@admin_bp.route("/trek", methods=["POST"])
@admin_required
def create_trek():
    data = request.get_json()
    name = data['name']
    location = data['location']
    difficulty = data['difficulty']
    duration = data['duration']
    total_slot = data['total_slots']

    if not name:
        return jsonify({"error": "name is required"})
    if not location:
        return jsonify({"error": "location is required"})
    if not difficulty:
        return jsonify({"error": "difficulty is required"})
    if not duration:
        return jsonify({"error": "duration is required"})
    if not total_slot:
        return jsonify({"error": "total slots is required"})
    
    trek = Trek(
        name = name,
        location=location,
        difficulty=difficulty,
        duration=duration,
        total_slots=total_slot,
        available_slots=total_slot
    )

    db.session.add(trek)
    db.session.commit()

    return jsonify({"Trek": trek.to_dict()})

@admin_bp.route("/trek/<int:trek_id>", methods=["PUT"])
@admin_required
def update_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    data = request.get_json()
    if "name" in data:
        trek.name = data["name"]

    if "location" in data:
        trek.location = data["location"]

    if "difficulty" in data:
        trek.difficulty = data["difficulty"]

    if "duration" in data:
        trek.duration = data["duration"]

    if "start_date" in data:
        trek.start_date = data["start_date"]

    if "end_date" in data:
        trek.end_date = data["end_date"]

    if "status" in data:
        trek.status = data["status"]

    db.session.commit()
    return jsonify({
        "message": "Trek updated",
        "trek": trek.to_dict()
    }), 201

@admin_bp.route("/trek/<int:trek_id>", methods=["DELETE"])
def delete_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    db.session.delete(trek)
    db.session.commit()

    return jsonify({"message": "Trek deleted successfully", "trek": trek.to_dict()}), 200

@admin_bp.route("/trek/<int:trek_id>/assign", methods=["POST"])
def delete_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)

    if not trek:
        return jsonify({"error": "trek is not existed"})

    data = request.get_json()
    staff_id = data.get("staff_id")

    if staff_id:
        staff = User.query.filter_by(role="staff").first()
        if not staff:
            return jsonify({"error": "staff member not found"}), 404

    trek.staff_id=staff_id
    db.session.commit()

    return jsonify({"message": "staff assigned successfullt", "trek": trek.to_dict()}), 201
