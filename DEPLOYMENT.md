# 🚀 Bike Maintenance API - Deployment Guide

This guide covers multiple deployment options for the Bike Maintenance Prediction API.

## 📋 Prerequisites

- Python 3.11+
- Docker & Docker Compose
- Git

## 🐳 Docker Deployment (Recommended)

### Quick Start

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd bike_maintenance
   ```

2. **Set up environment variables:**
   ```bash
   cp env.example .env
   # Edit .env with your configuration
   ```

3. **Deploy using the script:**
   ```bash
   # Linux/Mac
   chmod +x deploy.sh
   ./deploy.sh
   
   # Windows
   .\deploy.ps1
   ```

### Manual Docker Deployment

1. **Build and start services:**
   ```bash
   docker-compose up -d
   ```

2. **Check status:**
   ```bash
   docker-compose ps
   docker-compose logs -f
   ```

3. **Access the API:**
   - API: http://localhost:8000
   - Documentation: http://localhost:8000/docs
   - Health Check: http://localhost:8000/health

## ☁️ Cloud Deployment Options

### 1. Heroku

1. **Install Heroku CLI:**
   ```bash
   # Download from https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login and create app:**
   ```bash
   heroku login
   heroku create your-bike-maintenance-app
   ```

3. **Set environment variables:**
   ```bash
   heroku config:set ENVIRONMENT=production
   heroku config:set DATABASE_URL=your-database-url
   ```

4. **Deploy:**
   ```bash
   git push heroku main
   ```

### 2. Google App Engine

1. **Install Google Cloud SDK:**
   ```bash
   # Download from https://cloud.google.com/sdk/docs/install
   ```

2. **Initialize project:**
   ```bash
   gcloud init
   gcloud config set project your-project-id
   ```

3. **Deploy:**
   ```bash
   gcloud app deploy app.yaml
   ```

### 3. Azure Container Instances

1. **Install Azure CLI:**
   ```bash
   # Download from https://docs.microsoft.com/en-us/cli/azure/install-azure-cli
   ```

2. **Login and deploy:**
   ```bash
   az login
   az container create --resource-group your-rg --file azure-deploy.yml
   ```

### 4. AWS Elastic Beanstalk

1. **Create application:**
   ```bash
   eb init bike-maintenance-api --platform python-3.11
   eb create bike-maintenance-env
   ```

2. **Deploy:**
   ```bash
   eb deploy
   ```

## 🔧 Environment Configuration

### Required Environment Variables

```bash
# Database
DATABASE_URL=postgresql://user:password@host:port/database

# Application
ENVIRONMENT=production
DEBUG=False
LOG_LEVEL=INFO

# Security
SECRET_KEY=your-secret-key
API_KEY=your-api-key

# Model Paths
MODEL_PATH=./models/xgboost_model.pkl
SCALER_PATH=./models/scaler.pkl
```

### Database Setup

#### PostgreSQL (Recommended for Production)

1. **Install PostgreSQL:**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install postgresql postgresql-contrib
   
   # macOS
   brew install postgresql
   
   # Windows
   # Download from https://www.postgresql.org/download/windows/
   ```

2. **Create database:**
   ```sql
   CREATE DATABASE bike_maintenance;
   CREATE USER bike_user WITH PASSWORD 'bike_password';
   GRANT ALL PRIVILEGES ON DATABASE bike_maintenance TO bike_user;
   ```

#### SQLite (Development)

For development, the app will automatically use SQLite if no `DATABASE_URL` is provided.

## 📊 Monitoring & Health Checks

### Health Check Endpoint

The API includes a health check endpoint at `/health` that returns:
```json
{
  "status": "healthy",
  "timestamp": "2024-01-01T12:00:00.000000"
}
```

### Logging

Logs are available through:
- Docker: `docker-compose logs -f`
- Application: Check application logs in your deployment platform

## 🔒 Security Considerations

### Production Security Checklist

- [ ] Change default passwords
- [ ] Use HTTPS in production
- [ ] Set up proper CORS origins
- [ ] Implement rate limiting
- [ ] Use environment variables for secrets
- [ ] Regular security updates
- [ ] Database backups
- [ ] SSL/TLS certificates

### CORS Configuration

Update CORS settings in `main.py` for production:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://yourdomain.com"],  # Replace with your domain
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)
```

## 🚀 Performance Optimization

### Production Settings

1. **Increase workers:**
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
   ```

2. **Use Gunicorn (alternative):**
   ```bash
   gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

3. **Database connection pooling:**
   ```python
   # In database.py
   engine = create_engine(DATABASE_URL, pool_size=20, max_overflow=30)
   ```

## 🔄 CI/CD Pipeline

### GitHub Actions Example

Create `.github/workflows/deploy.yml`:
```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Deploy to Heroku
      uses: akhileshns/heroku-deploy@v3.12.12
      with:
        heroku_api_key: ${{ secrets.HEROKU_API_KEY }}
        heroku_app_name: ${{ secrets.HEROKU_APP_NAME }}
        heroku_email: ${{ secrets.HEROKU_EMAIL }}
```

## 🆘 Troubleshooting

### Common Issues

1. **Port already in use:**
   ```bash
   # Find process using port 8000
   lsof -i :8000
   # Kill process
   kill -9 <PID>
   ```

2. **Database connection issues:**
   - Check `DATABASE_URL` format
   - Verify database is running
   - Check firewall settings

3. **Model loading errors:**
   - Ensure model files exist in `models/` directory
   - Check file permissions

4. **Docker build failures:**
   ```bash
   # Clean Docker cache
   docker system prune -a
   # Rebuild
   docker-compose build --no-cache
   ```

### Getting Help

- Check logs: `docker-compose logs -f`
- API documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## 📈 Scaling

### Horizontal Scaling

1. **Load Balancer Setup:**
   ```bash
   # Using nginx (included in docker-compose.yml)
   docker-compose up -d nginx
   ```

2. **Multiple API Instances:**
   ```bash
   # Scale API service
   docker-compose up -d --scale api=3
   ```

### Database Scaling

- Use read replicas for read-heavy workloads
- Implement database sharding for large datasets
- Consider managed database services (AWS RDS, Google Cloud SQL)

## 📞 Support

For deployment issues:
1. Check the troubleshooting section
2. Review logs and error messages
3. Verify environment configuration
4. Test with minimal configuration first

---

**Happy Deploying! 🚀**
