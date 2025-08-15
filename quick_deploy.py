#!/usr/bin/env python3
"""
Quick Deployment Script for Bike Maintenance API
Opens the necessary websites for deployment
"""

import webbrowser
import time
import os

def main():
    print("🚀 Bike Maintenance API - Quick Deployment")
    print("=" * 50)
    print()
    
    # Step 1: Create GitHub Repository
    print("📋 Step 1: Create GitHub Repository")
    print("Opening your GitHub account...")
    webbrowser.open("https://github.com/Yashwanth1810")
    
    print("✅ Please create a new repository named 'bike-maintenance-api'")
    print("   - Make it Public")
    print("   - Don't initialize with README")
    print()
    
    input("Press Enter when you've created the repository...")
    
    # Step 2: Push to GitHub
    print("📋 Step 2: Push Code to GitHub")
    print("Running git commands...")
    
    os.system("git push -u origin main")
    
    print("✅ Code pushed to GitHub!")
    print()
    
    # Step 3: Deploy to Railway
    print("📋 Step 3: Deploy to Railway")
    print("Opening Railway...")
    webbrowser.open("https://railway.app")
    
    print("✅ Please:")
    print("   1. Sign up with GitHub")
    print("   2. Click 'New Project'")
    print("   3. Select 'Deploy from GitHub repo'")
    print("   4. Choose your 'bike-maintenance-api' repository")
    print()
    
    input("Press Enter when deployment is complete...")
    
    # Step 4: Get the URL
    print("📋 Step 4: Get Your Public URL")
    print("🎉 Your API is now deployed!")
    print()
    print("Share these URLs with others:")
    print("   - API: https://your-app-name.railway.app/")
    print("   - Docs: https://your-app-name.railway.app/docs")
    print("   - Health: https://your-app-name.railway.app/health")
    print()
    
    print("🚀 Deployment Complete!")
    print("Anyone can now access your Bike Maintenance API with just the link!")

if __name__ == "__main__":
    main()
