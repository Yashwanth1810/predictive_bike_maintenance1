#!/usr/bin/env python3
"""
Training script for the Bike Maintenance Prediction System
This script runs the complete pipeline:
1. Generate synthetic data
2. Calculate features
3. Train the ML model
"""

import logging
from generate_synthetic_data import generate_synthetic_data
from feature_engineering import FeatureEngineer
from ml_model import MaintenancePredictor

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    """Run the complete training pipeline"""
    logger.info("🚀 Starting Bike Maintenance Prediction System Training Pipeline")
    
    try:
        # Step 1: Generate synthetic data
        logger.info("📊 Step 1: Generating synthetic data...")
        generate_synthetic_data(num_bikes=100, days_of_history=90)
        logger.info("✅ Synthetic data generation completed")
        
        # Step 2: Calculate features
        logger.info("🔧 Step 2: Calculating features...")
        feature_engineer = FeatureEngineer()
        feature_engineer.calculate_features_for_all_bikes()
        logger.info("✅ Feature engineering completed")
        
        # Step 3: Train the model
        logger.info("🤖 Step 3: Training ML model...")
        predictor = MaintenancePredictor()
        success = predictor.train_model()
        
        if success:
            logger.info("✅ Model training completed successfully!")
            
            # Show model performance
            logger.info("📈 Model Performance Summary:")
            importance = predictor.get_feature_importance()
            if importance:
                logger.info("Feature Importance:")
                for feature, imp in importance:
                    logger.info(f"  {feature}: {imp:.3f}")
            
            # Test predictions
            predictions = predictor.predict_all_bikes()
            if predictions:
                logger.info(f"🎯 Generated predictions for {len(predictions)} bikes")
                logger.info("Top 5 high-risk bikes:")
                for i, pred in enumerate(predictions[:5]):
                    logger.info(f"  Bike {pred['bike_id']}: {pred['risk_level']} risk ({pred['failure_probability']:.3f})")
            
            logger.info("🎉 Training pipeline completed successfully!")
            logger.info("The system is ready to make predictions!")
            
        else:
            logger.error("❌ Model training failed!")
            return False
            
    except Exception as e:
        logger.error(f"❌ Error in training pipeline: {str(e)}")
        return False
    
    return True

if __name__ == "__main__":
    success = main()
    if success:
        logger.info("🎊 All done! Your bike maintenance prediction system is ready!")
    else:
        logger.error("💥 Training pipeline failed. Please check the logs above.")
