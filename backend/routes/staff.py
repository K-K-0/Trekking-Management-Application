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