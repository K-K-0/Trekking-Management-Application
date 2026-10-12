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
