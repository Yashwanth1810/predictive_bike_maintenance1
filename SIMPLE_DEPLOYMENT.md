# 🚀 Simple Deployment Guide (No Docker Required)

This guide helps you deploy the Bike Maintenance API without Docker.

## 📋 Prerequisites

- Python 3.11+
- pip (Python package installer)
- Git

## 🐍 Python-Only Deployment

### Step 1: Clone and Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd bike_maintenance

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Linux/Mac:
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt
```

### Step 3: Configure Environment

```bash
# Copy environment template
cp env.example .env

# Edit .env file with your settings
# For development, you can leave most settings as default
```

### Step 4: Run the Application

```bash
# Start the server
python start_server.py

# Or alternatively:
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### Step 5: Test the Deployment

```bash
# In a new terminal, run the test script
python test_deployment.py
```

## 🌐 Access Your API

Once running, you can access:

- **API Base URL**: http://localhost:8000
- **Interactive Documentation**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 📊 Database Options

### Option 1: SQLite (Default - No Setup Required)
The app will automatically use SQLite if no `DATABASE_URL` is set.

### Option 2: PostgreSQL (Recommended for Production)

1. **Install PostgreSQL:**
   - Windows: Download from https://www.postgresql.org/download/windows/
   - macOS: `brew install postgresql`
   - Ubuntu: `sudo apt-get install postgresql postgresql-contrib`

2. **Create Database:**
   ```sql
   CREATE DATABASE bike_maintenance;
   CREATE USER bike_user WITH PASSWORD 'bike_password';
   GRANT ALL PRIVILEGES ON DATABASE bike_maintenance TO bike_user;
   ```

3. **Update .env file:**
   ```bash
   DATABASE_URL=postgresql://bike_user:bike_password@localhost:5432/bike_maintenance
   ```

## 🔧 Production Deployment

### Using Gunicorn (Recommended for Production)

1. **Install Gunicorn:**
   ```bash
   pip install gunicorn
   ```

2. **Run with Gunicorn:**
   ```bash
   gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
   ```

### Using Systemd (Linux)

Create `/etc/systemd/system/bike-maintenance.service`:
```ini
[Unit]
Description=Bike Maintenance API
After=network.target

[Service]
User=your-user
WorkingDirectory=/path/to/bike_maintenance
Environment=PATH=/path/to/bike_maintenance/venv/bin
ExecStart=/path/to/bike_maintenance/venv/bin/gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable bike-maintenance
sudo systemctl start bike-maintenance
```

## ☁️ Cloud Deployment Options

### 1. Heroku (Free Tier Available)

1. **Install Heroku CLI:**
   - Download from https://devcenter.heroku.com/articles/heroku-cli

2. **Deploy:**
   ```bash
   heroku login
   heroku create your-bike-maintenance-app
   git push heroku main
   ```

### 2. Railway (Free Tier Available)

1. **Connect your GitHub repository**
2. **Railway will automatically detect and deploy your Python app**

### 3. Render (Free Tier Available)

1. **Connect your GitHub repository**
2. **Choose Python environment**
3. **Set build command: `pip install -r requirements.txt`**
4. **Set start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`**

### 4. PythonAnywhere (Free Tier Available)

1. **Upload your code**
2. **Install requirements: `pip install -r requirements.txt`**
3. **Configure WSGI file**
4. **Set up web app**

## 🔒 Security for Production

1. **Change default settings in .env:**
   ```bash
   ENVIRONMENT=production
   DEBUG=False
   SECRET_KEY=your-very-secure-secret-key
   ```

2. **Set up HTTPS:**
   - Use a reverse proxy like Nginx
   - Configure SSL certificates (Let's Encrypt)

3. **Database security:**
   - Use strong passwords
   - Restrict database access
   - Regular backups

## 🆘 Troubleshooting

### Common Issues

1. **Port already in use:**
   ```bash
   # Find process using port 8000
   netstat -ano | findstr :8000  # Windows
   lsof -i :8000                 # Linux/Mac
   ```

2. **Module not found errors:**
   ```bash
   # Make sure virtual environment is activated
   pip install -r requirements.txt
   ```

3. **Database connection issues:**
   - Check DATABASE_URL format
   - Verify database is running
   - Check firewall settings

### Getting Help

- Check logs in the terminal where you started the server
- Visit http://localhost:8000/docs for API documentation
- Test health endpoint: http://localhost:8000/health

## 📈 Performance Tips

1. **Use Gunicorn for production:**
   ```bash
   gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

2. **Database optimization:**
   - Use connection pooling
   - Add database indexes
   - Regular maintenance

3. **Caching:**
   - Consider Redis for caching
   - Implement response caching

---

**Happy Deploying! 🚀**
