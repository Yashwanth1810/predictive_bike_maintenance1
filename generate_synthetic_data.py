import random
import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from database import SessionLocal, Bike, Ride, MaintenanceRecord, create_tables
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def generate_synthetic_data(num_bikes=100, days_of_history=90):
    """
    Generate synthetic bike maintenance data
    
    Args:
        num_bikes: Number of bikes to generate data for
        days_of_history: Number of days of historical data to generate
    """
    logger.info(f"Generating synthetic data for {num_bikes} bikes over {days_of_history} days")
    
    # Create tables first
    create_tables()
    
    db = SessionLocal()
    
    try:
        # Create bikes
        bikes = []
        for i in range(1, num_bikes + 1):
            bike = Bike(
                bike_id=i,
                status="active",
                last_serviced_date=datetime.utcnow() - timedelta(days=random.randint(30, 180)),
                created_at=datetime.utcnow() - timedelta(days=random.randint(180, 365))
            )
            bikes.append(bike)
        
        db.add_all(bikes)
        db.commit()
        logger.info(f"Created {num_bikes} bikes")
        
        # Generate rides for each bike
        rides = []
        maintenance_records = []
        
        for bike_id in range(1, num_bikes + 1):
            # Generate rides for this bike
            bike_rides = generate_bike_rides(bike_id, days_of_history)
            rides.extend(bike_rides)
            
            # Generate maintenance records based on ride patterns
            bike_maintenance = generate_maintenance_records(bike_id, bike_rides)
            maintenance_records.extend(bike_maintenance)
        
        db.add_all(rides)
        db.add_all(maintenance_records)
        db.commit()
        
        logger.info(f"Generated {len(rides)} rides and {len(maintenance_records)} maintenance records")
        
    except Exception as e:
        logger.error(f"Error generating data: {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()

def generate_bike_rides(bike_id, days_of_history):
    """Generate realistic ride data for a single bike"""
    rides = []
    start_date = datetime.utcnow() - timedelta(days=days_of_history)
    
    # Some bikes are used more frequently than others
    usage_pattern = random.choice(['high', 'medium', 'low'])
    
    if usage_pattern == 'high':
        rides_per_day = random.randint(8, 15)
    elif usage_pattern == 'medium':
        rides_per_day = random.randint(4, 8)
    else:
        rides_per_day = random.randint(1, 4)
    
    current_date = start_date
    while current_date <= datetime.utcnow():
        # Generate rides for this day
        daily_rides = random.randint(0, rides_per_day)
        
        for _ in range(daily_rides):
            # Random time during the day
            ride_time = current_date + timedelta(
                hours=random.randint(6, 22),
                minutes=random.randint(0, 59)
            )
            
            # Ride characteristics
            ride_duration = random.uniform(10, 60)  # 10-60 minutes
            distance = ride_duration * random.uniform(0.1, 0.3)  # km/min
            avg_vibration = random.uniform(0.1, 0.8)  # vibration level
            
            # Weather conditions
            weather = random.choice(['sunny', 'rainy', 'cloudy'])
            temperature = random.uniform(5, 35)  # Celsius
            
            # Some bikes have "hard" usage patterns (high vibration, long rides)
            if random.random() < 0.2:  # 20% of bikes have hard usage
                avg_vibration = random.uniform(0.6, 1.0)
                ride_duration = random.uniform(30, 90)
                distance = ride_duration * random.uniform(0.2, 0.4)
            
            ride = Ride(
                bike_id=bike_id,
                ride_duration=ride_duration,
                distance=distance,
                avg_vibration=avg_vibration,
                weather_condition=weather,
                temperature=temperature,
                ride_date=ride_time
            )
            rides.append(ride)
        
        current_date += timedelta(days=1)
    
    return rides

def generate_maintenance_records(bike_id, rides):
    """Generate maintenance records based on ride patterns"""
    maintenance_records = []
    
    if not rides:
        return maintenance_records
    
    # Calculate average vibration and usage patterns
    avg_vibration = sum(r.avg_vibration for r in rides) / len(rides)
    total_distance = sum(r.distance for r in rides)
    rainy_rides = sum(1 for r in rides if r.weather_condition == 'rainy')
    
    # Determine failure probability based on usage patterns
    failure_probability = 0.0
    
    if avg_vibration > 0.6:
        failure_probability += 0.3
    if total_distance > 1000:  # km
        failure_probability += 0.2
    if rainy_rides > len(rides) * 0.3:  # More than 30% rainy rides
        failure_probability += 0.2
    
    # Generate maintenance records if failure probability is high
    if failure_probability > 0.3 and random.random() < failure_probability:
        # Determine which component failed
        component = random.choice(['brakes', 'chain', 'tires'])
        
        # Failure date is after some rides
        if len(rides) > 10:
            failure_ride = random.choice(rides[-10:])  # Pick from last 10 rides
            failure_date = failure_ride.ride_date + timedelta(days=random.randint(1, 7))
            
            maintenance_record = MaintenanceRecord(
                bike_id=bike_id,
                maintenance_date=failure_date,
                component_failed=component,
                description=f"Component failure detected: {component}",
                cost=random.uniform(50, 200)
            )
            maintenance_records.append(maintenance_record)
    
    return maintenance_records

if __name__ == "__main__":
    # Generate synthetic data
    generate_synthetic_data(num_bikes=100, days_of_history=90)
    
    logger.info("Synthetic data generation completed successfully!")
