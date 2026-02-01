from sqlalchemy import Column, Integer, String, Boolean, Time, ForeignKey
from database import Base

class Station(Base):
    __tablename__ = "stations"

    # Increased size to 20 to be safe
    code = Column(String(20), primary_key=True) 
    name = Column(String(100))
    zone = Column(String(10))
    is_boundary = Column(Boolean, default=False)

class Train(Base):
    __tablename__ = "trains"

    # FIXED: Increased size from 10 to 50 to prevent "Data too long" error
    number = Column(String(50), primary_key=True) 
    name = Column(String(100))
    origin_region = Column(String(20))

class Schedule(Base):
    __tablename__ = "schedules"

    id = Column(Integer, primary_key=True, autoincrement=True)
    # Match the new size in foreign keys
    train_number = Column(String(50), ForeignKey("trains.number")) 
    station_code = Column(String(20), ForeignKey("stations.code"))
    
    arrival_time = Column(Time, nullable=True)
    departure_time = Column(Time, nullable=True)
    day_count = Column(Integer)