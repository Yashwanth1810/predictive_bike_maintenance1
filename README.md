# Bike Maintenance Prediction System

A comprehensive predictive maintenance system for bike-sharing fleets that uses machine learning to predict component failures and optimize maintenance routes.

## 🚀 Features

- **Predictive Analytics**: ML model predicts component failure probability within 15 days
- **Real-time Dashboard**: Beautiful React dashboard with charts and statistics
- **Maintenance Prioritization**: Bikes ranked by failure risk
- **Route Optimization**: Optimized routes for maintenance crews
- **Synthetic Data Generation**: Realistic bike usage and maintenance data
- **RESTful API**: FastAPI backend with comprehensive endpoints

## 🏗️ System Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React Frontend│    │   FastAPI Backend│    │  PostgreSQL DB  │
│                 │    │                 │    │                 │
│ • Dashboard     │◄──►│ • ML Predictions│◄──►│ • Bikes         │
│ • Bike List     │    │ • Feature Eng.  │    │ • Rides         │
│ • Route Planning│    │ • Data Ingestion│    │ • Maintenance   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 🛠️ Technology Stack

### Backend
- **Python 3.8+**
- **FastAPI** - Modern web framework
- **SQLAlchemy** - ORM for database operations
- **PostgreSQL** - Primary database
- **XGBoost** - Machine learning model
- **Scikit-learn** - Feature preprocessing

### Frontend
- **React 18** - UI framework
- **Material-UI** - Component library
- **Recharts** - Data visualization
- **Axios** - HTTP client

## 📋 Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- PostgreSQL database
- pip (Python package manager)
- npm (Node package manager)

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <repository-url>
cd bike-maintenance-prediction
```

### 2. Backend Setup

#### Install Python Dependencies
```bash
pip install -r requirements.txt
```

#### Database Setup
1. Create a PostgreSQL database
2. Set up environment variables:
```bash
# Create .env file
echo "DATABASE_URL=postgresql://username:password@localhost:5432/bike_maintenance" > .env
```

#### Generate Data and Train Model
```bash
# Generate synthetic data and train the ML model
python train_model.py
```

#### Start the Backend Server
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### 3. Frontend Setup

#### Install Dependencies
```bash
cd frontend
npm install
```

#### Start the Development Server
```bash
npm start
```

The dashboard will be available at `http://localhost:3000`

## 📊 API Endpoints

### Core Endpoints
- `GET /` - API information
- `GET /health` - Health check
- `GET /bikes` - List all bikes
- `GET /predictions` - Get maintenance predictions
- `POST /rides` - Add new ride data
- `POST /plan_route` - Plan maintenance route

### Example API Usage
```bash
# Get all predictions
curl http://localhost:8000/predictions

# Add a new ride
curl -X POST http://localhost:8000/rides \
  -H "Content-Type: application/json" \
  -d '{
    "bike_id": 1,
    "ride_duration": 30.5,
    "distance": 8.2,
    "avg_vibration": 0.4,
    "weather_condition": "sunny",
    "temperature": 22.0
  }'

# Plan a route
curl -X POST http://localhost:8000/plan_route \
  -H "Content-Type: application/json" \
  -d '{"bike_ids": [1, 5, 10, 15]}'
```

## 🎯 Features in Detail

### 1. Predictive Maintenance
- **Failure Prediction**: ML model predicts component failure probability
- **Risk Levels**: High, Medium, Low risk categorization
- **15-day Lookahead**: Predicts failures within next 15 days
- **Component Focus**: Brakes, Chain, Tires

### 2. Feature Engineering
- Average vibration in last 10 rides
- Total kilometers since last maintenance
- Number of rainy rides in last 30 days
- Days since last service
- Average ride duration
- Total rides in last 30 days

### 3. Dashboard Features
- **Overview Statistics**: Total bikes, risk distribution
- **Interactive Charts**: Pie charts and bar charts
- **Priority List**: High-risk bikes highlighted
- **Search & Filter**: Find specific bikes or risk levels
- **Route Planning**: Select bikes for maintenance routes

### 4. Data Management
- **Synthetic Data**: Realistic bike usage patterns
- **Historical Data**: 3 months of ride history
- **Maintenance Records**: Component failure tracking
- **Real-time Updates**: Live feature calculations

## 📈 Model Performance

The XGBoost model provides:
- **Precision**: Accuracy of failure predictions
- **Recall**: Coverage of actual failures
- **F1-Score**: Balanced performance metric
- **Feature Importance**: Understanding of key factors

## 🔧 Configuration

### Environment Variables
```bash
DATABASE_URL=postgresql://user:pass@localhost:5432/bike_maintenance
```

### Model Parameters
- **Algorithm**: XGBoost Classifier
- **Features**: 6 engineered features
- **Training**: 80/20 train/test split
- **Evaluation**: Precision, Recall, F1-Score

## 🧪 Testing

### Backend Testing
```bash
# Test the API
curl http://localhost:8000/health

# Test predictions
curl http://localhost:8000/predictions
```

### Frontend Testing
```bash
cd frontend
npm test
```

## 📁 Project Structure

```
bike-maintenance-prediction/
├── main.py                 # FastAPI application
├── database.py             # Database models and configuration
├── feature_engineering.py  # Feature calculation logic
├── ml_model.py            # XGBoost model implementation
├── train_model.py         # Model training script
├── generate_synthetic_data.py # Data generation
├── requirements.txt       # Python dependencies
├── frontend/             # React application
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── App.js        # Main app component
│   │   └── index.js      # Entry point
│   ├── package.json      # Node dependencies
│   └── public/           # Static files
└── models/               # Saved ML models
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the API documentation at `http://localhost:8000/docs`
- Review the FastAPI interactive docs at `http://localhost:8000/redoc`

## 🚀 Deployment

### Production Deployment
1. Set up PostgreSQL database
2. Configure environment variables
3. Install dependencies
4. Train the model
5. Deploy FastAPI with uvicorn
6. Build and deploy React frontend

### Docker Deployment (Future)
```bash
# Build and run with Docker
docker-compose up -d
```

---

**Note**: This is a demonstration system using synthetic data. For production use, integrate with real bike-sharing IoT sensors and GPS data.
