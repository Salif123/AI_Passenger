import sys
import os

# --- FIX: Add parent directory to Python's search path ---
# This line finds the folder one level up (passenger_backend) and adds it to the system path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Now we can import from the parent folder
from database import SessionLocal, engine
from models import Base, Station, Train, Schedule
from datetime import time

# ... rest of your code (seed function) stays the same ...

# 1. Create all tables in MySQL
Base.metadata.create_all(bind=engine)

# 2. Start a session
db = SessionLocal()

def seed():
    print("🚀 Starting Data Seeding...")

    # --- A. ADD STATIONS ---
    stations = [
        Station(code="MAJN", name="Mangalore Jn", zone="SR", is_boundary=True),
        Station(code="CLT", name="Kozhikode", zone="SR", is_boundary=False),
        Station(code="SRR", name="Shoranur Jn", zone="SR", is_boundary=False),
        Station(code="ERS", name="Ernakulam Jn", zone="SR", is_boundary=False),
        Station(code="TVC", name="Trivandrum Central", zone="SR", is_boundary=False),
    ]

    for s in stations:
        # Only add if it doesn't exist
        if not db.query(Station).filter_by(code=s.code).first():
            db.add(s)

    # --- B. ADD TRAINS ---
    trains = [
        Train(number="12618", name="Mangala Lakshadweep Exp", origin_region="NORTH"),
        Train(number="16347", name="Trivandrum Express", origin_region="SOUTH"),
    ]

    for t in trains:
        if not db.query(Train).filter_by(number=t.number).first():
            db.add(t)

    # --- C. ADD SCHEDULES ---
    # We delete old schedules to avoid duplicates when re-running
    db.query(Schedule).delete()

    schedules = [
        # 1. Mangala Exp (12618) - Arrives late night
        Schedule(train_number="12618", station_code="MAJN", arrival_time=time(22,30), departure_time=time(22,40), day_count=1, stop_order=1),
        Schedule(train_number="12618", station_code="CLT",  arrival_time=time(1,55),  departure_time=time(2,00),  day_count=2, stop_order=2),
        Schedule(train_number="12618", station_code="SRR",  arrival_time=time(3,30),  departure_time=time(3,40),  day_count=2, stop_order=3),
        Schedule(train_number="12618", station_code="ERS",  arrival_time=time(7,00),  departure_time=None,        day_count=2, stop_order=4),

        # 2. Trivandrum Exp (16347) - Departs late night (Good connection for Mangala!)
        Schedule(train_number="16347", station_code="ERS",  arrival_time=None,        departure_time=time(23,00), day_count=1, stop_order=1),
        Schedule(train_number="16347", station_code="TVC",  arrival_time=time(5,00),  departure_time=None,        day_count=2, stop_order=2),
    ]

    for sch in schedules:
        db.add(sch)

    db.commit()
    print("✅ MySQL Database Seeded Successfully!")

if __name__ == "__main__":
    seed()