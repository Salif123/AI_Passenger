import sys
import os
import json
from datetime import datetime

# Path Setup
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
BACKEND_DIR = os.path.dirname(SCRIPT_DIR)
sys.path.append(BACKEND_DIR)

from database import SessionLocal, engine
from models import Base, Station, Train, Schedule

# Point to data folder
DATA_DIR = os.path.join(os.path.dirname(BACKEND_DIR), 'data')

def parse_time(t):
    try:
        if not t or str(t).strip() == "None": return None
        return datetime.strptime(str(t).split('.')[0], "%H:%M:%S").time()
    except:
        return None

def load_json(filename):
    with open(os.path.join(DATA_DIR, filename), 'r', encoding='utf-8') as f:
        return json.load(f)

def import_all():
    print("🚀 STARTING FULL IMPORT (All India)...")
    
    # Reset DB to clear partial data
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # 1. IMPORT ALL STATIONS
    print("🔹 Loading All Stations...")
    raw = load_json('stations.json')
    stations_data = [x['properties'] for x in raw['features']] if 'features' in raw else raw
    
    for row in stations_data:
        if row.get('code'):
            db.merge(Station(
                code=row.get('code'),
                name=row.get('name', 'Unknown'),
                zone=row.get('zone', 'Unknown')
            ))
    db.commit()
    print("✅ Stations Imported.")

    # 2. IMPORT ALL SCHEDULES & TRAINS
    print("🔹 Loading All Schedules (This will take 1-2 mins)...")
    raw_sch = load_json('schedules.json')
    
    # Unique Trains
    trains = {}
    for row in raw_sch:
        t_num = str(row.get('train_number'))
        if t_num not in trains and t_num != "None":
            trains[t_num] = row.get('train_name', f"Train {t_num}")

    # Bulk Insert Trains
    print(f"   -> Found {len(trains)} trains.")
    for t_num, t_name in trains.items():
        db.merge(Train(number=t_num[:49], name=t_name, origin_region="ALL"))
    db.commit()

    # Bulk Insert Schedules
    print("   -> Inserting Schedule Rows...")
    batch = []
    for row in raw_sch:
        if row.get('train_number') and row.get('station_code'):
            batch.append(Schedule(
                train_number=str(row.get('train_number'))[:49],
                station_code=row.get('station_code'),
                arrival_time=parse_time(row.get('arrival')),
                departure_time=parse_time(row.get('departure')),
                day_count=int(row.get('day') or 1)
            ))
            
            if len(batch) >= 5000:
                db.bulk_save_objects(batch)
                db.commit()
                batch = []
    
    if batch:
        db.bulk_save_objects(batch)
        db.commit()

    print("✅ SUCCESS: FULL DATABASE READY!")

if __name__ == "__main__":
    import_all()