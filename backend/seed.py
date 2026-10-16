from app import create_app
from database import db
from model.user import User
from model.trek import Trek
from model.booking import Booking
from werkzeug.security import generate_password_hash

app = create_app()


def make_user(name, email, password, role, status="Active"):
    return User(
        name=name,
        email=email,
        password=generate_password_hash(password),
        role=role,
        status=status
    )


def seed():
    with app.app_context():

        db.drop_all()
        db.create_all()

        print("Tables created...")

        # admin = make_user("Admin", "admin@app.com", "admin", "admin")

        staff = [
            make_user("Ravi Sharma", "ravi@app.com", "staff", "staff"),
            make_user("Meena Joshi", "meena@app.com", "staff", "staff"),
            make_user("Suresh Nair", "suresh@app.com", "staff", "staff"),
            make_user("Anita Desai", "anita@app.com", "staff", "staff"),
        ]

        users = [
            make_user("Arjun Patel", "arjun@gmail.com", "user", "user"),
            make_user("Priya Singh", "priya@gmail.com", "user", "user"),
            make_user("Karan Mehta", "karan@gmail.com", "user", "user"),
            make_user("Sneha Reddy", "sneha@gmail.com", "user", "user"),
            make_user("Rahul Verma", "rahul@gmail.com", "user", "user"),
            make_user("Amit Sharma", "amit@gmail.com", "user", "user"),
            make_user("Neha Kapoor", "neha@gmail.com", "user", "user"),
            make_user("Vikram Rao", "vikram@gmail.com", "user", "user"),
            make_user("Divya Iyer", "divya@gmail.com", "user", "user"),
            make_user("Rohan Gupta", "rohan@gmail.com", "user", "user"),
            make_user("Pooja Nair", "pooja@gmail.com", "user", "user", "Deactive"),
            make_user("Manish Yadav", "manish@gmail.com", "user", "user", "Blacklist"),
        ]

        # db.session.add(admin)
        db.session.add_all(staff)
        db.session.add_all(users)
        db.session.commit()

        print("Users seeded...")

        # key, name, location, difficulty, duration, total_slots, status, start, end, staff index
        trek_rows = [
            ("kedarnath", "Kedarnath Trek", "Uttarakhand", "Hard", 6, 20, "Completed", "2026-05-10", "2026-05-16", 0),
            ("valley", "Valley of Flowers", "Uttarakhand", "Moderate", 4, 30, "Completed", "2026-07-01", "2026-07-05", 0),
            ("triund", "Triund Trek", "Himachal Pradesh", "Easy", 2, 50, "Completed", "2026-06-20", "2026-06-22", 1),
            ("stok", "Stok Kangri", "Ladakh", "Hard", 7, 10, "Completed", "2026-08-05", "2026-08-11", 3),
            ("hampta", "Hampta Pass", "Himachal Pradesh", "Moderate", 5, 25, "Active", "2026-10-14", "2026-10-19", 0),
            ("kedarkantha", "Kedarkantha Trek", "Uttarakhand", "Moderate", 4, 30, "Active", "2026-10-12", "2026-10-16", 2),
            ("roopkund", "Roopkund Trek", "Uttarakhand", "Hard", 8, 8, "Closed", "2026-11-05", "2026-11-13", 1),
            ("chopta", "Chopta Chandrashila", "Uttarakhand", "Easy", 3, 40, "Open", "2026-11-20", "2026-11-23", 2),
            ("kheerganga", "Kheerganga Trek", "Himachal Pradesh", "Easy", 3, 35, "Open", "2026-11-28", "2026-11-30", None),
            ("everest", "Everest Base Camp", "Solukhumbu, Nepal", "Hard", 12, 15, "Open", "2026-12-01", "2026-12-12", 3),
            ("sandakphu", "Sandakphu Trek", "West Bengal", "Moderate", 6, 25, "Open", "2026-12-10", "2026-12-15", None),
            ("brahmatal", "Brahmatal Trek", "Uttarakhand", "Easy", 5, 20, "Open", "2027-01-15", "2027-01-19", 1),
        ]

        # trek key -> list of (user index, booking status)
        booking_plan = {
            "kedarnath": [(0, "Completed"), (1, "Completed"), (2, "Completed"), (3, "Completed"),
                          (4, "Completed"), (5, "Cancelled"), (6, "Completed")],
            "valley": [(1, "Completed"), (2, "Completed"), (7, "Completed"), (8, "Completed"),
                       (9, "Cancelled")],
            "triund": [(0, "Completed"), (3, "Completed"), (4, "Completed"), (5, "Completed"),
                       (6, "Completed"), (7, "Completed"), (9, "Completed")],
            "stok": [(2, "Completed"), (6, "Completed"), (8, "Completed")],
            "hampta": [(0, "Booked"), (1, "Booked"), (4, "Booked"), (7, "Booked"), (9, "Booked")],
            "kedarkantha": [(2, "Booked"), (3, "Booked"), (5, "Booked"), (8, "Booked")],
            "roopkund": [(0, "Booked"), (1, "Booked"), (2, "Booked"), (3, "Booked"), (4, "Booked"),
                         (5, "Booked"), (6, "Booked"), (7, "Booked"), (8, "Cancelled")],
            "chopta": [(1, "Booked"), (3, "Booked"), (6, "Booked"), (9, "Cancelled")],
            "everest": [(0, "Booked"), (2, "Booked"), (4, "Booked")],
            "sandakphu": [(5, "Booked"), (7, "Booked")],
            "brahmatal": [(1, "Booked"), (8, "Booked")],
            "kheerganga": [(3, "Booked"), (4, "Cancelled")],
        }

        treks = {}
        for key, name, location, difficulty, duration, total, status, start, end, staff_idx in trek_rows:
            used = sum(1 for _, s in booking_plan.get(key, []) if s in ("Booked", "Completed"))
            treks[key] = Trek(
                name=name,
                location=location,
                difficulty=difficulty,
                duration=duration,
                total_slots=total,
                available_slots=max(total - used, 0),
                status=status,
                start_date=start,
                end_date=end,
                staff_id=staff[staff_idx].id if staff_idx is not None else None
            )

        db.session.add_all(treks.values())
        db.session.commit()

        print("Treks seeded...")

        bookings = []
        for key, rows in booking_plan.items():
            for user_idx, status in rows:
                bookings.append(Booking(
                    user_id=users[user_idx].id,
                    trek_id=treks[key].id,
                    status=status
                ))

        db.session.add_all(bookings)
        db.session.commit()

        print("Bookings seeded...")
        print("\n✅ Seed complete!")
        print("\n── Login Credentials ──────────────────")
        print("Admin  → admin@app.com   / admin")
        print("Staff  → ravi@app.com    / staff   (also meena, suresh, anita @app.com)")
        print("User   → arjun@gmail.com / user    (also priya, karan, sneha, rahul... @gmail.com)")
        print("────────────────────────────────────────")


if __name__ == "__main__":
    seed()