import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from database import SessionLocal, Bike, Ride, MaintenanceRecord, BikeFeatures, create_tables
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class FeatureEngineer:
    def __init__(self):
        self.db = SessionLocal()
    
    def calculate_features_for_all_bikes(self):
        """Calculate features for all bikes in the fleet"""
        logger.info("Calculating features for all bikes...")
        
        try:
            # Get all bikes
            bikes = self.db.query(Bike).all()
            
            for bike in bikes:
                self.calculate_bike_features(bike.bike_id)
            
            logger.info(f"Features calculated for {len(bikes)} bikes")
            
        except Exception as e:
            logger.error(f"Error calculating features: {str(e)}")
            raise
        finally:
            self.db.close()
    
    def calculate_bike_features(self, bike_id):
        """Calculate features for a specific bike"""
        try:
            # Get bike's ride history
            rides = self.db.query(Ride).filter(Ride.bike_id == bike_id).order_by(Ride.ride_date.desc()).all()
            
            if not rides:
                # No rides for this bike, create default features
                features = BikeFeatures(
                    bike_id=bike_id,
                    avg_vibration_last_10_rides=0.0,
                    total_km_since_last_maintenance=0.0,
                    num_rides_in_rain_last_30_days=0,
                    days_since_last_serviced=0,
                    avg_ride_duration_last_10_rides=0.0,
                    total_rides_last_30_days=0,
                    last_updated=datetime.utcnow()
                )
            else:
                # Calculate features
                features = self._extract_features(bike_id, rides)
            
            # Update or insert features
            existing_features = self.db.query(BikeFeatures).filter(BikeFeatures.bike_id == bike_id).first()
            
            if existing_features:
                # Update existing features
                for key, value in features.__dict__.items():
                    if not key.startswith('_'):
                        setattr(existing_features, key, value)
                existing_features.last_updated = datetime.utcnow()
            else:
                # Insert new features
                self.db.add(features)
            
            self.db.commit()
            
        except Exception as e:
            logger.error(f"Error calculating features for bike {bike_id}: {str(e)}")
            self.db.rollback()
            raise
    
    def _extract_features(self, bike_id, rides):
        """Extract features from ride data"""
        now = datetime.utcnow()
        
        # Convert to DataFrame for easier manipulation
        rides_df = pd.DataFrame([
            {
                'ride_date': ride.ride_date,
                'ride_duration': ride.ride_duration,
                'distance': ride.distance,
                'avg_vibration': ride.avg_vibration,
                'weather_condition': ride.weather_condition
            }
            for ride in rides
        ])
        
        # Sort by date (most recent first)
        rides_df = rides_df.sort_values('ride_date', ascending=False)
        
        # 1. Average vibration in last 10 rides
        last_10_rides = rides_df.head(10)
        avg_vibration_last_10_rides = last_10_rides['avg_vibration'].mean() if len(last_10_rides) > 0 else 0.0
        
        # 2. Total kilometers since last maintenance
        bike = self.db.query(Bike).filter(Bike.bike_id == bike_id).first()
        last_maintenance_date = bike.last_serviced_date if bike and bike.last_serviced_date else datetime.min
        
        rides_since_maintenance = rides_df[rides_df['ride_date'] > last_maintenance_date]
        total_km_since_last_maintenance = rides_since_maintenance['distance'].sum()
        
        # 3. Number of rides in rain in last 30 days
        thirty_days_ago = now - timedelta(days=30)
        rides_last_30_days = rides_df[rides_df['ride_date'] >= thirty_days_ago]
        num_rides_in_rain_last_30_days = len(rides_last_30_days[rides_last_30_days['weather_condition'] == 'rainy'])
        
        # 4. Days since last serviced
        days_since_last_serviced = (now - last_maintenance_date).days if last_maintenance_date != datetime.min else 0
        
        # 5. Average ride duration in last 10 rides
        avg_ride_duration_last_10_rides = last_10_rides['ride_duration'].mean() if len(last_10_rides) > 0 else 0.0
        
        # 6. Total rides in last 30 days
        total_rides_last_30_days = len(rides_last_30_days)
        
        # Create features object
        features = BikeFeatures(
            bike_id=bike_id,
            avg_vibration_last_10_rides=avg_vibration_last_10_rides,
            total_km_since_last_maintenance=total_km_since_last_maintenance,
            num_rides_in_rain_last_30_days=num_rides_in_rain_last_30_days,
            days_since_last_serviced=days_since_last_serviced,
            avg_ride_duration_last_10_rides=avg_ride_duration_last_10_rides,
            total_rides_last_30_days=total_rides_last_30_days,
            last_updated=now
        )
        
        return features
    
    def get_features_dataframe(self):
        """Get all bike features as a pandas DataFrame"""
        try:
            features = self.db.query(BikeFeatures).all()
            
            if not features:
                return pd.DataFrame()
            
            # Convert to DataFrame
            features_data = []
            for feature in features:
                features_data.append({
                    'bike_id': feature.bike_id,
                    'avg_vibration_last_10_rides': feature.avg_vibration_last_10_rides,
                    'total_km_since_last_maintenance': feature.total_km_since_last_maintenance,
                    'num_rides_in_rain_last_30_days': feature.num_rides_in_rain_last_30_days,
                    'days_since_last_serviced': feature.days_since_last_serviced,
                    'avg_ride_duration_last_10_rides': feature.avg_ride_duration_last_10_rides,
                    'total_rides_last_30_days': feature.total_rides_last_30_days
                })
            
            return pd.DataFrame(features_data)
            
        except Exception as e:
            logger.error(f"Error getting features DataFrame: {str(e)}")
            return pd.DataFrame()

def main():
    """Main function to run feature engineering"""
    logger.info("Starting feature engineering process...")
    
    # Create tables if they don't exist
    create_tables()
    
    # Initialize feature engineer
    feature_engineer = FeatureEngineer()
    
    # Calculate features for all bikes
    feature_engineer.calculate_features_for_all_bikes()
    
    # Get features DataFrame
    features_df = feature_engineer.get_features_dataframe()
    
    if not features_df.empty:
        logger.info(f"Feature engineering completed. Generated features for {len(features_df)} bikes")
        logger.info("Feature statistics:")
        logger.info(features_df.describe())
    else:
        logger.warning("No features were generated. Check if there's data in the database.")

if __name__ == "__main__":
    main()
