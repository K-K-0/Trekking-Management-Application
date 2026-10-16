from celery_worker import celery

from flask_mail import Message
from mail import mail
from model.user import User
from model.trek import Trek
from model.booking import Booking


@celery.task
def send_trek_remainder():
    upcoming_treks = Trek.query.filter_by(status="Open").all()

    for trek in upcoming_treks:
        bookings = Booking.query.filter_by(trek_id=trek.id, status="Booked").all()

        for booking in bookings:
            user = User.query.get(booking.user_id)

            msg = Message(
                subject="Upcoming Trek Remainder",
                recipients=[user.email]
            )
            msg.body = f"""
                Hello {user.name},

                Reminder for your upcoming trek.

                Trek: {trek.name}
                Location: {trek.location}
                Start Date: {trek.start_date}
                End Date: {trek.end_date}

                Please be prepared.

                - Trekking Management Team
                
            """

            mail.send(msg)

            return "Daily Remainder sent"