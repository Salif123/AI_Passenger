from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal
from logic import find_routes, check_current_booking, check_seat_availability, get_train_details
from datetime import datetime

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {"message": "Passenger System Online 🚄"}

# --- UPDATED ROUTE ---
@app.get("/api/routes")
def get_routes(source: str, dest: str, date: str = None, db: Session = Depends(get_db)):
    """
    Finds trains between source and destination on a specific date.
    """
    # 1. Handle missing date (Default to Today)
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")
        
    print(f"📡 API Request: {source} -> {dest} on {date}")

    # 2. Call Logic with ALL 4 ARGUMENTS
    results = find_routes(db, source.upper(), dest.upper(), date)
    
    return {"count": len(results), "routes": results}

@app.get("/api/train/{train_no}")
def get_train(train_no: str, db: Session = Depends(get_db)):
    train = get_train_details(db, train_no)
    if not train:
        raise HTTPException(status_code=404, detail="Train not found")
    booking_status = check_current_booking(train_no)
    return {"number": train.number, "name": train.name, "booking_status": booking_status}

@app.get("/api/availability")
def get_availability(train_no: str, source: str, dest: str, date: str):
    return check_seat_availability(train_no, source, dest, date)