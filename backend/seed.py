from app import create_app
from database import db
from model.user import User
from model.trek import Trek
from model.booking import Booking
from werkzeug.security import generate_password_hash

app = create_app()
def seed():
    with app.app_context():

        # Drop and recreate all tables
        db.drop_all()
        db.create_all()

        print("Tables created...")       

        # ──────────────────────────────
        # 2. STAFF
        # ──────────────────────────────
        staff1 = User(
            name="Ravi Sharma",
            email="ravi@app.com",
            password=generate_password_hash("staff"),
            role="staff",
            status="Active"
        )

        staff2 = User(
            name="Meena Joshi",
            email="meena@app.com",
            password=generate_password_hash("staff"),
            role="staff",
            status="Active"
        )

        # ──────────────────────────────
        # 3. USERS
        # ──────────────────────────────
        user1 = User(
            name="Arjun Patel",
            email="arjun@gmail.com",
            password=generate_password_hash("user"),
            role="user",
            status="Active"
        )

        user2 = User(
            name="Priya Singh",
            email="priya@gmail.com",
            password=generate_password_hash("user"),
            role="user",
            status="Active"
        )

        user3 = User(
            name="Karan Mehta",
            email="karan@gmail.com",
            password=generate_password_hash("user"),
            role="user",
            status="Active"
        )

        # Add all users first to get IDs
        db.session.add_all([staff1, staff2, user1, user2, user3])
        db.session.commit()

        print("Users seeded...")

        # ──────────────────────────────
        # 4. TREKS
        # ──────────────────────────────
        trek1 = Trek(
            name="Kedarnath Trek",
            location="Uttarakhand",
            difficulty="Hard",
            duration=6,
            total_slots=20,
            available_slots=15,
            status="Open",
            start_date="2026-06-10",
            end_date="2026-06-16",
            staff_id=staff1.id
        )

        trek2 = Trek(
            name="Valley of Flowers",
            location="Uttarakhand",
            difficulty="Moderate",
            duration=4,
            total_slots=30,
            available_slots=25,
            status="Open",
            start_date="2026-07-01",
            end_date="2026-07-05",
            staff_id=staff1.id
        )

        trek3 = Trek(
            name="Triund Trek",
            location="Himachal Pradesh",
            difficulty="Easy",
            duration=2,
            total_slots=50,
            available_slots=40,
            status="Open",
            start_date="2026-06-20",
            end_date="2026-06-22",
            staff_id=staff2.id
        )

        trek4 = Trek(
            name="Roopkund Trek",
            location="Uttarakhand",
            difficulty="Hard",
            duration=8,
            total_slots=15,
            available_slots=0,
            status="Closed",
            start_date="2026-05-01",
            end_date="2026-05-09",
            staff_id=staff2.id
        )

        trek5 = Trek(
            name="Hampta Pass",
            location="Himachal Pradesh",
            difficulty="Moderate",
            duration=5,
            total_slots=25,
            available_slots=10,
            status="Open",
            start_date="2026-08-01",
            end_date="2026-08-06",
            staff_id=staff1.id
        )

        trek6 = Trek(
            name="Chopta Chandrashila",
            location="Uttarakhand",
            difficulty="Easy",
            duration=3,
            total_slots=40,
            available_slots=35,
            status="Pending",
            start_date="2026-09-10",
            end_date="2026-09-13",
            staff_id=None
        )

        db.session.add_all([trek1, trek2, trek3, trek4, trek5, trek6])
        db.session.commit()

        print("Treks seeded...")

        # ──────────────────────────────
        # 5. BOOKINGS
        # ──────────────────────────────
        booking1 = Booking(
            user_id=user1.id,
            trek_id=trek1.id,
            status="Booked"
        )

        booking2 = Booking(
            user_id=user1.id,
            trek_id=trek3.id,
            status="Completed"
        )

        booking3 = Booking(
            user_id=user2.id,
            trek_id=trek2.id,
            status="Booked"
        )

        booking4 = Booking(
            user_id=user2.id,
            trek_id=trek4.id,
            status="Cancelled"
        )

        booking5 = Booking(
            user_id=user3.id,
            trek_id=trek5.id,
            status="Booked"
        )

        booking6 = Booking(
            user_id=user3.id,
            trek_id=trek1.id,
            status="Booked"
        )

        db.session.add_all([booking1, booking2, booking3, booking4, booking5, booking6])
        db.session.commit()

        print("Bookings seeded...")
        print("\n✅ Seed complete!")
        print("\n── Login Credentials ──────────────────")
        print("Staff  → ravi@app.com    / staff")
        print("Staff  → meena@app.com   / staff")
        print("User   → arjun@gmail.com     / user")
        print("User   → priya@gmail.com     / user")
        print("User   → karan@gmail.com     / user")
        print("────────────────────────────────────────")

if __name__ == "__main__":
    seed()