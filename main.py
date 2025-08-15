from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional
import logging

from database import get_db, Bike, Ride, MaintenanceRecord, create_tables
from feature_engineering import FeatureEngineer
from ml_model import MaintenancePredictor

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Bike Maintenance Prediction API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for API requests/responses
class RideData(BaseModel):
    bike_id: int
    ride_duration: float
    distance: float
    avg_vibration: float
    weather_condition: str = "sunny"
    temperature: float = 20.0

class PredictionResponse(BaseModel):
    bike_id: int
    failure_probability: float
    risk_level: str
    recommended_maintenance: str
    last_service_date: Optional[str]

class RouteRequest(BaseModel):
    bike_ids: List[int]

class RouteResponse(BaseModel):
    route: List[int]
    total_distance: float
    estimated_time: float

# Initialize models
feature_engineer = FeatureEngineer()
predictor = MaintenancePredictor()

@app.on_event("startup")
async def startup_event():
    """Initialize the application"""
    logger.info("Starting Bike Maintenance Prediction API...")
    create_tables()
    logger.info("Database tables created/verified")

@app.get("/")
async def root():
    return {"message": "Bike Maintenance Prediction API", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring"""
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

@app.post("/rides", response_model=dict)
async def add_ride(ride_data: RideData, db: Session = Depends(get_db)):
    """Add a new ride to the database"""
    try:
        # Validate bike exists
        bike = db.query(Bike).filter(Bike.bike_id == ride_data.bike_id).first()
        if not bike:
            raise HTTPException(status_code=404, detail="Bike not found")
        
        # Create new ride record
        new_ride = Ride(
            bike_id=ride_data.bike_id,
            ride_duration=ride_data.ride_duration,
            distance=ride_data.distance,
            avg_vibration=ride_data.avg_vibration,
            weather_condition=ride_data.weather_condition,
            temperature=ride_data.temperature,
            ride_date=datetime.utcnow()
        )
        
        db.add(new_ride)
        db.commit()
        db.refresh(new_ride)
        
        logger.info(f"Added ride for bike {ride_data.bike_id}")
        
        return {
            "message": "Ride added successfully",
            "ride_id": new_ride.ride_id,
            "bike_id": new_ride.bike_id
        }
        
    except Exception as e:
        logger.error(f"Error adding ride: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/predictions", response_model=List[PredictionResponse])
async def get_predictions(db: Session = Depends(get_db)):
    """Get maintenance predictions for all bikes"""
    try:
        # Update features first
        feature_engineer.calculate_features_for_all_bikes()
        
        # Get predictions
        predictions = predictor.predict_all_bikes()
        
        if not predictions:
            raise HTTPException(status_code=404, detail="No predictions available")
        
        # Format response
        response = []
        for pred in predictions:
            bike = db.query(Bike).filter(Bike.bike_id == pred['bike_id']).first()
            last_service_date = bike.last_serviced_date.isoformat() if bike and bike.last_serviced_date else None
            
            # Determine recommended maintenance
            if pred['risk_level'] == "High":
                recommended = "Immediate maintenance required"
            elif pred['risk_level'] == "Medium":
                recommended = "Schedule maintenance within 1 week"
            else:
                recommended = "Routine check recommended"
            
            response.append(PredictionResponse(
                bike_id=pred['bike_id'],
                failure_probability=pred['failure_probability'],
                risk_level=pred['risk_level'],
                recommended_maintenance=recommended,
                last_service_date=last_service_date
            ))
        
        return response
        
    except Exception as e:
        logger.error(f"Error getting predictions: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/bikes", response_model=List[dict])
async def get_bikes(db: Session = Depends(get_db)):
    """Get all bikes with their current status"""
    try:
        bikes = db.query(Bike).all()
        
        response = []
        for bike in bikes:
            response.append({
                "bike_id": bike.bike_id,
                "status": bike.status,
                "last_serviced_date": bike.last_serviced_date.isoformat() if bike.last_serviced_date else None,
                "created_at": bike.created_at.isoformat()
            })
        
        return response
        
    except Exception as e:
        logger.error(f"Error getting bikes: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/bikes/{bike_id}", response_model=dict)
async def get_bike(bike_id: int, db: Session = Depends(get_db)):
    """Get details of a specific bike"""
    try:
        bike = db.query(Bike).filter(Bike.bike_id == bike_id).first()
        
        if not bike:
            raise HTTPException(status_code=404, detail="Bike not found")
        
        # Get ride count for this bike
        ride_count = db.query(Ride).filter(Ride.bike_id == bike_id).count()
        
        # Get maintenance count for this bike
        maintenance_count = db.query(MaintenanceRecord).filter(MaintenanceRecord.bike_id == bike_id).count()
        
        return {
            "bike_id": bike.bike_id,
            "status": bike.status,
            "last_serviced_date": bike.last_serviced_date.isoformat() if bike.last_serviced_date else None,
            "created_at": bike.created_at.isoformat(),
            "total_rides": ride_count,
            "maintenance_count": maintenance_count
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting bike {bike_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/bikes/{bike_id}/predictions", response_model=PredictionResponse)
async def get_bike_prediction(bike_id: int, db: Session = Depends(get_db)):
    """Get maintenance prediction for a specific bike"""
    try:
        # Check if bike exists
        bike = db.query(Bike).filter(Bike.bike_id == bike_id).first()
        if not bike:
            raise HTTPException(status_code=404, detail="Bike not found")
        
        # Update features first
        feature_engineer.calculate_features_for_all_bikes()
        
        # Get prediction for this specific bike
        prediction = predictor.predict_single_bike(bike_id)
        
        if not prediction:
            raise HTTPException(status_code=404, detail="Prediction not available for this bike")
        
        # Determine recommended maintenance
        if prediction['risk_level'] == "High":
            recommended = "Immediate maintenance required"
        elif prediction['risk_level'] == "Medium":
            recommended = "Schedule maintenance within 1 week"
        else:
            recommended = "Routine check recommended"
        
        return PredictionResponse(
            bike_id=prediction['bike_id'],
            failure_probability=prediction['failure_probability'],
            risk_level=prediction['risk_level'],
            recommended_maintenance=recommended,
            last_service_date=bike.last_serviced_date.isoformat() if bike.last_serviced_date else None
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting prediction for bike {bike_id}: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.post("/plan_route", response_model=RouteResponse)
async def plan_route(route_request: RouteRequest):
    """Plan an optimized route for maintenance crew"""
    try:
        # For now, return a simple route (in production, integrate with Mapbox API)
        bike_ids = route_request.bike_ids
        
        if not bike_ids:
            raise HTTPException(status_code=400, detail="No bike IDs provided")
        
        # Simple route planning (nearest neighbor)
        route = bike_ids.copy()
        
        # Calculate estimated distance and time
        total_distance = len(bike_ids) * 2.5  # Assume 2.5 km average between bikes
        estimated_time = len(bike_ids) * 30  # Assume 30 minutes per bike
        
        return RouteResponse(
            route=route,
            total_distance=total_distance,
            estimated_time=estimated_time
        )
        
    except Exception as e:
        logger.error(f"Error planning route: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

@app.get("/stats")
async def get_stats(db: Session = Depends(get_db)):
    """Get system statistics"""
    try:
        total_bikes = db.query(Bike).count()
        total_rides = db.query(Ride).count()
        total_maintenance = db.query(MaintenanceRecord).count()
        
        # Get risk distribution
        predictions = predictor.predict_all_bikes()
        if predictions:
            high_risk = sum(1 for p in predictions if p['risk_level'] == 'High')
            medium_risk = sum(1 for p in predictions if p['risk_level'] == 'Medium')
            low_risk = sum(1 for p in predictions if p['risk_level'] == 'Low')
        else:
            high_risk = medium_risk = low_risk = 0
        
        return {
            "total_bikes": total_bikes,
            "total_rides": total_rides,
            "total_maintenance_records": total_maintenance,
            "risk_distribution": {
                "high_risk": high_risk,
                "medium_risk": medium_risk,
                "low_risk": low_risk
            }
        }
        
    except Exception as e:
        logger.error(f"Error getting stats: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
