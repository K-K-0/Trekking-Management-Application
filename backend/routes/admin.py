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