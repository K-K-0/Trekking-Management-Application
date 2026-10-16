import csv
import os
from celery_worker import celery
from app import create_app

from model.booking import Booking


@celery.task
def export_booking_history(user_id):
    app = create_app()
    with app.app_context():

        bookings = Booking.query.filter_by(
            user_id=user_id
        ).all()

        os.makedirs("exports", exist_ok=True)

        filename = f"exports/booking_history_{user_id}.csv"
        with open(filename, "w", newline="") as file:

            writer = csv.writer(file)

            writer.writerow([
                "Booking ID",
                "Trek Name",
                "Location",
                "Status"
            ])

            for booking in bookings:

                writer.writerow([
                    booking.id,
                    booking.treks.name,
                    booking.treks.location,
                    booking.status
                ])

        return {
            "message": "CSV exported successfully"
        }