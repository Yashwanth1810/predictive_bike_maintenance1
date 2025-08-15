# 🚀 Quick Start Guide - Bike Maintenance API

Get your Bike Maintenance Prediction API running in minutes!

## ⚡ Super Quick Start (5 minutes)

### Option 1: One-Command Setup (Recommended)

```bash
# Clone the repository
git clone <your-repo-url>
cd bike_maintenance

# Run the setup script
python setup.py

# Activate virtual environment
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # Linux/Mac

# Start the server
python start_server.py
```

### Option 2: Manual Setup

```bash
# 1. Clone and enter directory
git clone <your-repo-url>
cd bike_maintenance

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
venv\Scripts\activate  # Windows
# OR
source venv/bin/activate  # Linux/Mac

# 4. Install dependencies
pip install -r requirements.txt

# 5. Start the server
python start_server.py
```

## 🌐 Access Your API

Once running, visit:

- **API**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 🧪 Test Your Deployment

```bash
# In a new terminal (with venv activated)
python test_deployment.py
```

## 📋 What You Get

✅ **Complete API** with 10+ endpoints  
✅ **Machine Learning** predictions  
✅ **Database** with sample data  
✅ **Interactive Documentation**  
✅ **Health Monitoring**  
✅ **Production Ready** configuration  

## 🐳 Docker Users

If you have Docker installed:

```bash
# Quick Docker deployment
docker-compose up -d

# Or use the deployment script
./deploy.sh  # Linux/Mac
.\deploy.ps1  # Windows
```

## ☁️ Deploy to Cloud

### Free Options:

1. **Heroku** (Free tier):
   ```bash
   heroku create your-app-name
   git push heroku main
   ```

2. **Railway** (Free tier):
   - Connect GitHub repo
   - Auto-deploys

3. **Render** (Free tier):
   - Connect GitHub repo
   - Set build: `pip install -r requirements.txt`
   - Set start: `uvicorn main:app --host 0.0.0.0 --port $PORT`

## 📚 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API info |
| `/health` | GET | Health check |
| `/bikes` | GET | List all bikes |
| `/bikes/{id}` | GET | Get bike details |
| `/rides` | POST | Add new ride |
| `/predictions` | GET | Get all predictions |
| `/bikes/{id}/predictions` | GET | Get bike prediction |
| `/stats` | GET | System statistics |
| `/plan_route` | POST | Plan maintenance route |

## 🔧 Configuration

Edit `.env` file for customization:

```bash
# Database (SQLite by default)
DATABASE_URL=sqlite:///./bike_maintenance.db

# Environment
ENVIRONMENT=development
DEBUG=True

# Model paths
MODEL_PATH=./models/xgboost_model.pkl
SCALER_PATH=./models/scaler.pkl
```

## 🆘 Need Help?

1. **Check logs** in the terminal where you started the server
2. **Visit docs** at http://localhost:8000/docs
3. **Run tests** with `python test_deployment.py`
4. **See troubleshooting** in `SIMPLE_DEPLOYMENT.md`

## 📖 More Information

- **Simple Deployment**: `SIMPLE_DEPLOYMENT.md`
- **Full Deployment Guide**: `DEPLOYMENT.md`
- **Project Overview**: `README.md`
- **Presentation Guide**: `PRESENTATION_GUIDE.md`

---

**You're all set! 🎉**

Your Bike Maintenance API is now running and ready to use!

