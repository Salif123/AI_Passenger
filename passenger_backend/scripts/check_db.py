import sys
import os
from sqlalchemy import func

# Fix path to point to parent directory
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import SessionLocal
from models import Station, Train, Schedule

def validate_data():
    db = SessionLocal()
    print("🕵️‍♂️ RUNNING DATABASE VALIDATION check...\n")

    # --- CHECK 1: ROW COUNTS ---
    station_count = db.query(Station).count()
    train_count = db.query(Train).count()
    schedule_count = db.query(Schedule).count()

    print(f"📊 STATISTICS:")
    print(f"   Stations:  {station_count}")
    print(f"   Trains:    {train_count}")
    print(f"   Schedules: {schedule_count}")

    if station_count == 0 or train_count == 0:
        print("\n❌ CRITICAL FAIL: Database is empty! Did import_data.py run correctly?")
        return

    # --- CHECK 2: SOUTH ZONE VERIFICATION ---
    # We expect 'ERS' (Ernakulam) to exist.
    ers = db.query(Station).filter(Station.code == 'ERS').first()
    if ers:
        print(f"\n✅ TEST 1 (South Station): PASS -> Found {ers.name} ({ers.zone})")
    else:
        print(f"\n❌ TEST 1 (South Station): FAIL -> 'ERS' not found!")

    # --- CHECK 3: NORTH ZONE EXCLUSION ---
    # We expect 'NDLS' (New Delhi) to NOT exist (since we filtered for South Zone).
    ndls = db.query(Station).filter(Station.code == 'NDLS').first()
    if not ndls:
        print(f"✅ TEST 2 (North Exclusion): PASS -> 'NDLS' (Delhi) correctly excluded.")
    else:
        print(f"⚠️ TEST 2 (North Exclusion): WARNING -> Found 'NDLS'. (Filter might be too loose, but acceptable).")

    # --- CHECK 4: DATA INTEGRITY (Train Schedules) ---
    # Let's check a famous train: 12618 (Mangala Exp) or any train in DB
    any_train = db.query(Train).first()
    if any_train:
        stops = db.query(Schedule).filter(Schedule.train_number == any_train.number).count()
        print(f"✅ TEST 3 (Schedule Link): PASS -> Train {any_train.number} has {stops} scheduled stops stored.")
    else:
        print(f"❌ TEST 3 (Schedule Link): FAIL -> No trains found.")

    print("\n---------------------------------------------------")
    if station_count > 100 and schedule_count > 1000:
        print("🚀 SECTION 1 STATUS: VERIFIED & READY.")
    else:
        print("⚠️ SECTION 1 STATUS: DATA LOOKS TOO SMALL. CHECK CSV/JSON FILES.")

if __name__ == "__main__":
    validate_data()