import sys
import os
from sqlalchemy import or_

# Setup path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from database import SessionLocal
from models import Train, Schedule

def search_train():
    db = SessionLocal()
    
    print("\n🚆 PASSENGER: TRAIN SEARCH TOOL")
    print("--------------------------------")
    
    while True:
        query = input("\n🔎 Enter Train Number or Name (or 'q' to quit): ").strip()
        if query.lower() == 'q': break
        
        # SEARCH LOGIC: Check Number OR Name (partial match)
        results = db.query(Train).filter(
            or_(
                Train.number == query,
                Train.name.ilike(f"%{query}%") # ilike = case insensitive search
            )
        ).all()
        
        if not results:
            print("❌ No trains found. (Remember: We only have South Zone trains!)")
        else:
            print(f"✅ Found {len(results)} train(s):")
            for t in results:
                # Get start/end stations from schedule
                stops = db.query(Schedule).filter(Schedule.train_number == t.number).order_by(Schedule.day_count, Schedule.arrival_time).all()
                start = stops[0].station_code if stops else "?"
                end = stops[-1].station_code if stops else "?"
                
                print(f"   • [{t.number}] {t.name} ({start} -> {end})")

if __name__ == "__main__":
    search_train()