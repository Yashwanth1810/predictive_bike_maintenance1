from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

# Database configuration - Using SQLite for development
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./bike_maintenance.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Bike(Base):
    __tablename__ = "bikes"
    
    bike_id = Column(Integer, primary_key=True, index=True)
    status = Column(String, default="active")  # active, maintenance, retired
    last_serviced_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Ride(Base):
    __tablename__ = "rides"
    
    ride_id = Column(Integer, primary_key=True, index=True)
    bike_id = Column(Integer, index=True)
    ride_duration = Column(Float)  # in minutes
    distance = Column(Float)  # in kilometers
    avg_vibration = Column(Float)  # average vibration during ride
    ride_date = Column(DateTime, default=datetime.utcnow)
    weather_condition = Column(String, default="sunny")  # sunny, rainy, cloudy
    temperature = Column(Float, default=20.0)  # in Celsius

class MaintenanceRecord(Base):
    __tablename__ = "maintenance_records"
    
    record_id = Column(Integer, primary_key=True, index=True)
    bike_id = Column(Integer, index=True)
    maintenance_date = Column(DateTime, default=datetime.utcnow)
    component_failed = Column(String)  # brakes, chain, tires
    description = Column(Text, nullable=True)
    cost = Column(Float, nullable=True)

class BikeFeatures(Base):
    __tablename__ = "bike_features"
    
    bike_id = Column(Integer, primary_key=True, index=True)
    avg_vibration_last_10_rides = Column(Float, default=0.0)
    total_km_since_last_maintenance = Column(Float, default=0.0)
    num_rides_in_rain_last_30_days = Column(Integer, default=0)
    days_since_last_serviced = Column(Integer, default=0)
    avg_ride_duration_last_10_rides = Column(Float, default=0.0)
    total_rides_last_30_days = Column(Integer, default=0)
    last_updated = Column(DateTime, default=datetime.utcnow)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def create_tables():
    Base.metadata.create_all(bind=engine)
