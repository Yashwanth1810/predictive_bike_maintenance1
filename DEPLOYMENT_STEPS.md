# 🚀 **Bike Maintenance API - Deployment Steps**

## **Step 1: Create GitHub Repository**

1. **Go to your GitHub account:** https://github.com/Yashwanth1810
2. **Click "New" or "Create repository"**
3. **Repository name:** `bike-maintenance-api`
4. **Make it Public** (so Railway can access it)
5. **Don't initialize with README** (we already have one)
6. **Click "Create repository"**

## **Step 2: Push Code to GitHub**

Run these commands in your terminal:

```bash
# Make sure you're in the bike_maintenance folder
cd C:\Infotact_Internship_Projects\bike_maintenance

# Update the remote URL to your new repository
git remote set-url origin https://github.com/Yashwanth1810/bike-maintenance-api.git

# Push to GitHub
git push -u origin main
```

## **Step 3: Deploy to Railway (Easiest Method)**

1. **Go to Railway:** https://railway.app
2. **Sign up with GitHub** (free)
3. **Click "New Project"**
4. **Select "Deploy from GitHub repo"**
5. **Choose your `bike-maintenance-api` repository**
6. **Railway will automatically:**
   - Detect it's a Python app
   - Install dependencies from `requirements.txt`
   - Start the server using the `Procfile`
   - Give you a public URL

## **Step 4: Get Your Public URL**

Once deployed, Railway will give you a URL like:
```
https://bike-maintenance-api-production-xxxx.up.railway.app
```

## **Step 5: Share Your API**

Now anyone can access your API at:
- **API Info:** `https://your-app-name.railway.app/`
- **Documentation:** `https://your-app-name.railway.app/docs`
- **Health Check:** `https://your-app-name.railway.app/health`
- **All Bikes:** `https://your-app-name.railway.app/bikes`
- **Predictions:** `https://your-app-name.railway.app/predictions`

## **Alternative: Deploy to Render**

If Railway doesn't work, try Render:

1. **Go to Render:** https://render.com
2. **Sign up with GitHub**
3. **Click "New +" → "Web Service"**
4. **Connect your GitHub repository**
5. **Configure:**
   - **Name:** `bike-maintenance-api`
   - **Environment:** `Python`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`

## **🎉 You're Done!**

Your Bike Maintenance API will be publicly accessible and anyone can use it with just the link!

---

**Need help?** Check the logs in Railway/Render dashboard if something goes wrong.
