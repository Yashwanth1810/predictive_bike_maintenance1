# 🚴 Bike Maintenance Prediction API

A FastAPI-based web service that predicts bike maintenance needs using machine learning.

## 🚀 Quick Start

### Local Development

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Yashwanth1810/predictive_bike_maintenance.git
   cd predictive_bike_maintenance
   ```

2. **Set up virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Mac/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API:**
   ```bash
   uvicorn main:app --reload
   ```

5. **Access the API:**
   - **API Info:** http://localhost:8000/
   - **Documentation:** http://localhost:8000/docs
   - **Health Check:** http://localhost:8000/health

## 🌐 Live API

**Deployed on Railway:** [https://predictive-bike-maintenance-production.up.railway.app](https://predictive-bike-maintenance-production.up.railway.app)

- **API Documentation:** `/docs`
- **Health Check:** `/health`
- **All Bikes:** `/bikes`
- **Predictions:** `/predictions`

## 📊 Features

- 🚴 **Bike Management:** Add, view, and manage bikes
- 🔮 **Predictive Maintenance:** ML-powered failure predictions
- 📈 **Ride Analytics:** Track ride data and maintenance history
- 🏥 **Health Monitoring:** Real-time API status checks
- 📚 **Interactive Documentation:** Auto-generated API docs

## 🔧 API Endpoints

### Core Endpoints
- `GET /` - API information
- `GET /health` - Health check
- `GET /docs` - Interactive API documentation

### Bike Management
- `GET /bikes` - Get all bikes
- `POST /bikes` - Add a new bike
- `GET /bikes/{bike_id}` - Get specific bike

### Ride Data
- `POST /rides` - Add ride data
- `GET /rides` - Get all ride data

### Predictions
- `POST /predictions` - Get maintenance predictions
- `GET /predictions` - Get all predictions

## 🛠️ Technology Stack

- **Backend:** FastAPI (Python)
- **Database:** SQLite (local) / PostgreSQL (production)
- **ML:** XGBoost, Scikit-learn
- **Deployment:** Railway
- **Documentation:** Auto-generated OpenAPI/Swagger

## 📁 Project Structure

```
bike_maintenance/
├── main.py                 # FastAPI application
├── database.py            # Database models and setup
├── ml_model.py            # Machine learning model
├── requirements.txt       # Python dependencies
├── Procfile              # Railway deployment config
├── runtime.txt           # Python version
├── models/               # Trained ML models
├── csv_data/            # Sample data
└── README.md            # This file
```

## 🚀 Deployment

This project is configured for easy deployment on Railway:

1. **Fork/Clone** this repository
2. **Connect** to Railway
3. **Deploy** - Railway automatically detects Python and installs dependencies
4. **Access** your live API instantly

## 📝 License

This project is open source and available under the MIT License.
