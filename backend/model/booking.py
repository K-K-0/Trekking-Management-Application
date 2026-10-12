from database import db
from datetime import datetime

class Booking(db.Model):
    __tablename__ = 'bookings'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    trek_id = db.Column(db.Integer, db.ForeignKey("treks.id"), nullable=False)

    booking_date = db.Column(db.DateTime, default=datetime.now)
    status = db.Column(db.String(20), nullable=False, default="Booked")

    user = db.relationship("User", back_populates="bookings")
    treks = db.relationship("Trek", back_populates="bookings")

    __table_args__ = (
        db.UniqueConstraint("user_id", "trek_id", name="unique_user_trek"),
    )

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "user_name": self.user.name,
            "trek_id": self.trek_id,
            "trek_name": self.treks.name,
            "trek_location": self.treks.location,
            "booking_date": self.booking_date,
            "status": self.status,
            "user_email": self.user.email,
            "start_date": self.treks.start_date
        }