from celery_worker import celery

from flask_mail import Message
from mail import mail
from model.user import User
from model.trek import Trek
from model.booking import Booking

@celery.task
def monthly_admin_report():

    total_treks = Trek.query.count()
    total_users = User.query.filter_by(role="user").count()
    total_bookings = Booking.query.count()
    completed_treks = Trek.query.filter_by(status="Completed").count()
    admin = User.query.filter_by(role="admin").first()

    html = f"""
    <h2>Monthly Trekking Report</h2>

    <ul>
        <li>Total Treks: {total_treks}</li>
        <li>Total Users: {total_users}</li>
        <li>Total Bookings: {total_bookings}</li>
        <li>Completed Treks: {completed_treks}</li>
    </ul>
    """

    msg = Message(
        subject="Monthly Trekking Report",
        recipients=[admin.email]
    )

    msg.html = html
    mail.send(msg)

    return "Monthly report sent"