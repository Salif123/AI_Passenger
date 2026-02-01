from datetime import datetime, timedelta, time
from sqlalchemy.orm import Session
from sqlalchemy import or_, text
from models import Schedule, Train, Station

def get_train_details(db: Session, train_no: str):
    return db.query(Train).filter(Train.number == train_no).first()

# --- CORE ROUTING ALGORITHM (Now accepts 4 arguments) ---
def find_routes(db: Session, source: str, destination: str, travel_date_str: str):
    print(f"🔎 Searching routes from {source} to {destination} on {travel_date_str}...")
    routes = []
    
    # Parse the user's travel date
    try:
        start_date_obj = datetime.strptime(travel_date_str, "%Y-%m-%d").date()
    except:
        start_date_obj = datetime.now().date()

    # SQL: Get Trains
    sql_query = text("""
    SELECT t.number, t.name, s1.departure_time, s2.arrival_time, s1.day_count, s2.day_count
    FROM trains t
    JOIN schedules s1 ON t.number = s1.train_number
    JOIN schedules s2 ON t.number = s2.train_number
    WHERE s1.station_code = :src 
      AND s2.station_code = :dst
      AND s1.departure_time IS NOT NULL 
      AND s2.arrival_time IS NOT NULL
    """)
    
    results = db.execute(sql_query, {"src": source, "dst": destination}).fetchall()
    
    for row in results:
        # row: 0=Num, 1=Name, 2=DepTime, 3=ArrTime, 4=DaySrc, 5=DayDst
        
        # 1. Logic Check
        if row[2] is None or row[3] is None: continue

        valid_direction = False
        if row[5] > row[4]: valid_direction = True
        elif row[5] == row[4] and row[3] > row[2]: valid_direction = True
        
        if valid_direction:
            # 2. DATE MATH
            days_travelled = row[5] - row[4]
            end_date_obj = start_date_obj + timedelta(days=days_travelled)

            routes.append({
                "type": "DIRECT",
                "train_no": row[0],
                "train_name": row[1],
                "departs": str(row[2]),
                "arrives": str(row[3]),
                "date_start": start_date_obj.strftime("%a, %d %b"),
                "date_end": end_date_obj.strftime("%a, %d %b"),
                "risk": "NONE"
            })

    return routes

# --- 9 PM RULE ---
def check_current_booking(train_no: str):
    now = datetime.now()
    if 10 <= now.hour < 11:
        return {"status": "OPENING_SOON", "msg": "Tatkal Opens in 30 mins!"}
    return {"status": "NORMAL", "msg": "Regular Booking"}

# --- HYBRID AVAILABILITY ---
def check_seat_availability(train_no: str, source: str, dest: str, date: str):
    try:
        dt = datetime.strptime(date, "%Y-%m-%d")
        is_weekend = dt.weekday() in [4, 6] 
        if is_weekend:
            return {"status": "WAITLIST", "prob": 45, "color": "orange", "msg": "High Rush"}
        else:
            return {"status": "AVAILABLE", "prob": 92, "color": "green", "msg": "Available"}
    except:
        return {"status": "UNKNOWN", "prob": 0, "color": "gray", "msg": "Error"}