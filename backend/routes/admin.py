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
    bookings = Booking.query.order_by(Booking.booking_date.desc()).limit(5).all()
    return jsonify({
        "total_treks": Trek.query.count(),
        "total_users": User.query.filter_by(role="user").count(),
        "total_staff": User.query.filter_by(role="staff").count(),
        "total_bookings": Booking.query.count(),
        "recent_bookings": [b.to_dict() for b in bookings]
    })

@admin_bp.route("/bookings", methods=["GET"])
@admin_required
def bookings():
    bookings = Booking.query.order_by(Booking.booking_date.desc()).all()
    result = [b.to_dict() for b in bookings]
    return jsonify(result)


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
@admin_required
def delete_trek(trek_id):
    trek = Trek.query.get_or_404(trek_id)
    db.session.delete(trek)
    db.session.commit()

    return jsonify({"message": "Trek deleted successfully", "trek": trek.to_dict()}), 200

@admin_bp.route("/trek/<int:trek_id>/assign", methods=["POST"])
@admin_required
def assign_trek(trek_id):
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

@admin_bp.route("/staff", methods=["GET"])
def get_staff():
    staff = User.query.filter_by(role="staff").all()
    result = [s.to_dict() for s in staff]
    return jsonify(result), 200

@admin_bp.route("/staff", methods=["POST"])
@admin_required
def create_staff():

    data = request.get_json()
    name = data["name"]
    email = data["email"]
    password = generate_password_hash(data["password"])

    if User.query.filter_by(email=email).first():
        return jsonify({'error': "email is already existed"})

    staff = User(
        name=name,
        email=email,
        password=password,
        role="staff",
        status="Active"
    )

    db.session.add(staff)
    db.session.commit()

    return jsonify({'message': 'staff added successfully', 'staff': staff.to_dict()}), 200

@admin_bp.route('/staff/<int:staff_id>', methods=["DELETE"])
@admin_required
def delete_staff(staff_id):
    staff = User.query.filter_by(id=staff_id,role='staff').first()
    db.session.delete(staff)
    db.session.commit()
    return jsonify({"message": "staff deleted successfully", "trek": staff.to_dict()}), 200

@admin_bp.route("/staff/<int:user_id>/status", methods=["POST"])
@admin_required
def updatestaff_status(user_id):
    user = User.query.get_or_404(user_id)
    data = request.get_json()
    new_status = data["status"]

    allowed = ["Active", "Deactive", "Blacklist"]
    if new_status not in allowed:
        return jsonify({"error": f"status must be one of {allowed}"})

    user.status = new_status
    db.session.commit()
    return jsonify({'message': f"status updated to {new_status}", "user": user.to_dict()}), 200


@admin_bp.route('/user', methods=['GET'])
@admin_required
def get_users():
    users = User.query.filter_by(role="user").all()
    result = [u.to_dict() for u in users]
    return jsonify(result)

@admin_bp.route("/user/<int:user_id>/status", methods=["POST"])
@admin_required
def update_status(user_id):
    user = User.query.get_or_404(user_id)
    data = request.get_json()
    new_status = data["status"]

    allowed = ["Active", "Deactive", "Blacklist"]
    if new_status not in allowed:
        return jsonify({"error": f"status must be one of {allowed}"})

    user.status = new_status
    db.session.commit()
    return jsonify({'message': f"status updated to {new_status}", "user": user.to_dict()}), 200

@admin_bp.route('/search/trek', methods=['GET'])
@admin_required
def search_trek():
    q    = request.args.get("q", "").strip()

    if not q:
        return jsonify({'error': 'query required'}), 404
    
    result = Trek.query.filter(
        Trek.name.ilike(f"%{q}%") | Trek.location.ilike(f"%{q}%")
    ).all()
    return jsonify([t.to_dict() for t in result])
    
@admin_bp.route('/search/user', methods=['GET'])
@admin_required
def search_user():
    q    = request.args.get("q", "").strip()

    if not q:
        return jsonify({'error': 'query required'}), 404
    
    result = User.query.filter(
                User.role == 'user',
                User.name.ilike(f"%{q}%") | User.email.ilike(f"%{q}%")
            ).all()
            
    return jsonify([t.to_dict() for t in result])

@admin_bp.route('/search/staff', methods=['GET'])
@admin_required
def search_staff():
    q    = request.args.get("q", "").strip()

    if not q:
        return jsonify({'error': 'query required'}), 404
    
    result = User.query.filter(
                User.role == 'staff',
                User.name.ilike(f"%{q}%") | User.email.ilike(f"%{q}%")
            ).all()
    return jsonify([t.to_dict() for t in result])


@admin_bp.route("bookings", methods=["GET"])
@admin_required
def get_bookings():
    bookings = Booking.query.all()
    result = [b.to_dict() for b in bookings]
    return jsonify(result), 200

@admin_bp.route("/stats", methods=["GET"])
@admin_required
def stats():

    from sqlalchemy import func
    treks_by_status = {}

    trek_status_data = (
        db.session.query(Trek.status, func.count(Trek.id))
        .group_by(Trek.status)
        .all()
    )

    for status, count in trek_status_data:
        treks_by_status[status] = count

    treks_by_difficulty = {}

    difficulty_data = (
        db.session.query(Trek.difficulty, func.count(Trek.id))
        .group_by(Trek.difficulty)
        .all()
    )

    for difficulty, count in difficulty_data:
        treks_by_difficulty[difficulty] = count


    bookings_by_status = {}

    booking_data = (
        db.session.query(Booking.status, func.count(Booking.id))
        .group_by(Booking.status)
        .all()
    )

    for status, count in booking_data:
        bookings_by_status[status] = count


    popular_data = (
        db.session.query(
            Trek,
            func.count(Booking.id).label("booking_count")
        )
        .outerjoin(Booking)
        .group_by(Trek.id)
        .order_by(func.count(Booking.id).desc())
        .limit(5)
        .all()
    )

    popular_treks = []

    for trek, booking_count in popular_data:

        popular_treks.append({
            "trek_id": trek.id,
            "trek_name": trek.name,
            "location": trek.location,
            "difficulty": trek.difficulty,
            "booking_count": booking_count
        })


    staff_users = User.query.filter_by(role="staff").all()

    staff_workload = []

    for staff in staff_users:

        total_participants = 0

        for trek in staff.treks:
            total_participants += len(trek.bookings)

        staff_workload.append({
            "staff_id": staff.id,
            "staff_name": staff.name,
            "total_participants": total_participants
        })

    summary = {
        "total_treks": Trek.query.count(),

        "total_users":
            User.query.filter_by(role="user").count(),

        "total_staff":
            User.query.filter_by(role="staff").count(),

        "total_bookings":
            Booking.query.count(),

        "completed_treks":
            Trek.query.filter_by(status="Completed").count(),

        "open_treks":
            Trek.query.filter_by(status="Open").count(),

        "active_bookings":
            Booking.query.filter_by(status="Booked").count(),
    }


    return jsonify({
        "treks_by_status": treks_by_status,

        "treks_by_difficulty": treks_by_difficulty,

        "bookings_by_status": bookings_by_status,

        "popular_treks": popular_treks,

        "staff_workload": staff_workload,

        "summary": summary
    }), 200