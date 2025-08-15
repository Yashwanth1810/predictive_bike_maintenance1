import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from database import SessionLocal, Bike, Ride, MaintenanceRecord, BikeFeatures
from feature_engineering import FeatureEngineer
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_score, recall_score, f1_score, classification_report
from sklearn.preprocessing import StandardScaler
import joblib
import logging
import os

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MaintenancePredictor:
    def __init__(self, model_path="models/xgboost_model.pkl", scaler_path="models/scaler.pkl"):
        self.model_path = model_path
        self.scaler_path = scaler_path
        self.model = None
        self.scaler = StandardScaler()
        self.feature_columns = [
            'avg_vibration_last_10_rides',
            'total_km_since_last_maintenance',
            'num_rides_in_rain_last_30_days',
            'days_since_last_serviced',
            'avg_ride_duration_last_10_rides',
            'total_rides_last_30_days'
        ]
        
        # Create models directory if it doesn't exist
        os.makedirs("models", exist_ok=True)
        
        # Load model if it exists
        self.load_model()
    
    def prepare_training_data(self):
        """Prepare training data with labels"""
        logger.info("Preparing training data...")
        
        db = SessionLocal()
        
        try:
            # Get all bike features
            features = db.query(BikeFeatures).all()
            
            if not features:
                logger.error("No features found. Run feature engineering first.")
                return None, None
            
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
            
            features_df = pd.DataFrame(features_data)
            
            # Get maintenance records for labeling
            maintenance_records = db.query(MaintenanceRecord).all()
            
            # Create labels: 1 if component failed in next 15 days, 0 otherwise
            labels = []
            
            for _, row in features_df.iterrows():
                bike_id = row['bike_id']
                
                # Get maintenance records for this bike
                bike_maintenance = [mr for mr in maintenance_records if mr.bike_id == bike_id]
                
                # Check if any maintenance occurred within 15 days of the feature calculation
                # For simplicity, we'll use the last_updated date as reference
                feature_date = datetime.utcnow()  # This should be the actual feature calculation date
                
                label = 0
                for maintenance in bike_maintenance:
                    days_until_maintenance = (maintenance.maintenance_date - feature_date).days
                    if 0 <= days_until_maintenance <= 15:
                        label = 1
                        break
                
                labels.append(label)
            
            features_df['failure_label'] = labels
            
            # Separate features and labels
            X = features_df[self.feature_columns]
            y = features_df['failure_label']
            
            logger.info(f"Training data prepared: {len(X)} samples, {sum(y)} positive cases")
            
            return X, y
            
        except Exception as e:
            logger.error(f"Error preparing training data: {str(e)}")
            return None, None
        finally:
            db.close()
    
    def train_model(self):
        """Train the XGBoost model"""
        logger.info("Training XGBoost model...")
        
        # Prepare training data
        X, y = self.prepare_training_data()
        
        if X is None or y is None:
            logger.error("Could not prepare training data")
            return False
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train XGBoost model
        self.model = xgb.XGBClassifier(
            n_estimators=100,
            max_depth=6,
            learning_rate=0.1,
            random_state=42,
            eval_metric='logloss'
        )
        
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate model
        y_pred = self.model.predict(X_test_scaled)
        
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        
        logger.info(f"Model Performance:")
        logger.info(f"Precision: {precision:.3f}")
        logger.info(f"Recall: {recall:.3f}")
        logger.info(f"F1-Score: {f1:.3f}")
        
        # Save model and scaler
        self.save_model()
        
        return True
    
    def save_model(self):
        """Save the trained model and scaler"""
        try:
            if self.model is not None:
                joblib.dump(self.model, self.model_path)
                joblib.dump(self.scaler, self.scaler_path)
                logger.info(f"Model saved to {self.model_path}")
                logger.info(f"Scaler saved to {self.scaler_path}")
        except Exception as e:
            logger.error(f"Error saving model: {str(e)}")
    
    def load_model(self):
        """Load the trained model and scaler"""
        try:
            if os.path.exists(self.model_path) and os.path.exists(self.scaler_path):
                self.model = joblib.load(self.model_path)
                self.scaler = joblib.load(self.scaler_path)
                logger.info("Model and scaler loaded successfully")
                return True
            else:
                logger.info("No saved model found. Train a new model first.")
                return False
        except Exception as e:
            logger.error(f"Error loading model: {str(e)}")
            return False
    
    def predict_failure_probability(self, bike_id):
        """Predict failure probability for a specific bike"""
        if self.model is None:
            logger.error("Model not loaded. Train or load a model first.")
            return None
        
        db = SessionLocal()
        
        try:
            # Get bike features
            features = db.query(BikeFeatures).filter(BikeFeatures.bike_id == bike_id).first()
            
            if not features:
                logger.error(f"No features found for bike {bike_id}")
                return None
            
            # Prepare features
            feature_data = np.array([
                features.avg_vibration_last_10_rides,
                features.total_km_since_last_maintenance,
                features.num_rides_in_rain_last_30_days,
                features.days_since_last_serviced,
                features.avg_ride_duration_last_10_rides,
                features.total_rides_last_30_days
            ]).reshape(1, -1)
            
            # Scale features
            feature_data_scaled = self.scaler.transform(feature_data)
            
            # Predict probability
            failure_probability = self.model.predict_proba(feature_data_scaled)[0][1]
            
            return failure_probability
            
        except Exception as e:
            logger.error(f"Error predicting for bike {bike_id}: {str(e)}")
            return None
        finally:
            db.close()
    
    def predict_all_bikes(self):
        """Predict failure probabilities for all bikes"""
        if self.model is None:
            logger.error("Model not loaded. Train or load a model first.")
            return None
        
        db = SessionLocal()
        
        try:
            # Get all bike features
            features = db.query(BikeFeatures).all()
            
            predictions = []
            
            for feature in features:
                probability = self.predict_failure_probability(feature.bike_id)
                
                if probability is not None:
                    # Determine risk level
                    if probability >= 0.7:
                        risk_level = "High"
                    elif probability >= 0.4:
                        risk_level = "Medium"
                    else:
                        risk_level = "Low"
                    
                    predictions.append({
                        'bike_id': feature.bike_id,
                        'failure_probability': probability,
                        'risk_level': risk_level,
                        'avg_vibration': feature.avg_vibration_last_10_rides,
                        'total_km': feature.total_km_since_last_maintenance,
                        'days_since_service': feature.days_since_last_serviced
                    })
            
            # Sort by failure probability (highest first)
            predictions.sort(key=lambda x: x['failure_probability'], reverse=True)
            
            return predictions
            
        except Exception as e:
            logger.error(f"Error predicting all bikes: {str(e)}")
            return None
        finally:
            db.close()
    
    def predict_single_bike(self, bike_id: int):
        """Predict failure probability for a single bike"""
        if self.model is None:
            logger.error("Model not loaded. Train or load a model first.")
            return None
        
        db = SessionLocal()
        
        try:
            # Get bike features
            features = db.query(BikeFeatures).filter(BikeFeatures.bike_id == bike_id).first()
            
            if not features:
                logger.error(f"No features found for bike {bike_id}")
                return None
            
            probability = self.predict_failure_probability(bike_id)
            
            if probability is not None:
                # Determine risk level
                if probability >= 0.7:
                    risk_level = "High"
                elif probability >= 0.4:
                    risk_level = "Medium"
                else:
                    risk_level = "Low"
                
                return {
                    'bike_id': bike_id,
                    'failure_probability': probability,
                    'risk_level': risk_level,
                    'avg_vibration': features.avg_vibration_last_10_rides,
                    'total_km': features.total_km_since_last_maintenance,
                    'days_since_service': features.days_since_last_serviced
                }
            
            return None
            
        except Exception as e:
            logger.error(f"Error predicting for bike {bike_id}: {str(e)}")
            return None
        finally:
            db.close()
    
    def get_feature_importance(self):
        """Get feature importance from the trained model"""
        if self.model is None:
            logger.error("Model not loaded. Train or load a model first.")
            return None
        
        importance = self.model.feature_importances_
        feature_importance = dict(zip(self.feature_columns, importance))
        
        # Sort by importance
        sorted_importance = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)
        
        return sorted_importance

def main():
    """Main function to train the model"""
    logger.info("Starting ML model training...")
    
    # Initialize predictor
    predictor = MaintenancePredictor()
    
    # Train model
    success = predictor.train_model()
    
    if success:
        logger.info("Model training completed successfully!")
        
        # Show feature importance
        importance = predictor.get_feature_importance()
        if importance:
            logger.info("Feature Importance:")
            for feature, imp in importance:
                logger.info(f"  {feature}: {imp:.3f}")
        
        # Test predictions
        predictions = predictor.predict_all_bikes()
        if predictions:
            logger.info(f"Generated predictions for {len(predictions)} bikes")
            logger.info("Top 5 high-risk bikes:")
            for i, pred in enumerate(predictions[:5]):
                logger.info(f"  Bike {pred['bike_id']}: {pred['risk_level']} risk ({pred['failure_probability']:.3f})")
    else:
        logger.error("Model training failed!")

if __name__ == "__main__":
    main()
