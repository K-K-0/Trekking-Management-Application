from database import db
from datetime import datetime

class Trek(db.Model):
    __tablename__ = 'treks'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(150), nullable=False)
    difficulty = db.Column(db.String(50), nullable=False)
    duration = db.Column(db.Integer, nullable=False)

    available_slots = db.Column(db.Integer, nullable=False, default=0)
    total_slots = db.Column(db.Integer, nullable=False, default=0)

    status = db.Column(db.String(30), nullable=False, default="Pending")
    start_date = db.Column(db.String(20), nullable=True)
    end_date = db.Column(db.String(20), nullable=True)

    created_at = db.Column(db.DateTime, default=datetime.now)

    staff_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    staff = db.relationship("User", back_populates="treks", foreign_keys=[staff_id], lazy='selectin')
    bookings = db.relationship("Booking", back_populates="treks", cascade="all, delete-orphan")


    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "location": self.location,
            "difficulty": self.difficulty,
            "duration": self.duration,
            "available_slots": self.available_slots,
            "total_slots": self.total_slots,
            "status": self.status,
            "start_date": self.start_date if self.start_date else None,
            "end_date": self.end_date if self.end_date  else None,
            "staff_id": self.staff_id,
            "staff_name": self.staff.name if self.staff else None,
            "cretaed_At": self.created_at.isoformat(),
        }
       

