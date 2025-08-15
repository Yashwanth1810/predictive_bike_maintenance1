#!/usr/bin/env python3
"""
Cloud Deployment Helper for Bike Maintenance API
"""

import os
import sys
import subprocess
import webbrowser
from pathlib import Path

def print_header():
    """Print deployment header"""
    print("🚀 Bike Maintenance API - Cloud Deployment")
    print("=" * 50)
    print("Choose your deployment platform:")
    print()

def check_git_status():
    """Check if code is ready for deployment"""
    print("📋 Checking deployment readiness...")
    
    # Check if git is initialized
    if not Path(".git").exists():
        print("❌ Git repository not initialized!")
        print("   Run: git init")
        return False
    
    # Check if there are uncommitted changes
    try:
        result = subprocess.run(["git", "status", "--porcelain"], 
                              capture_output=True, text=True, check=True)
        if result.stdout.strip():
            print("⚠️  You have uncommitted changes!")
            print("   Please commit your changes before deploying:")
            print("   git add .")
            print("   git commit -m 'Ready for deployment'")
            return False
        else:
            print("✅ Code is ready for deployment")
            return True
    except subprocess.CalledProcessError:
        print("❌ Git not available")
        return False

def deploy_railway():
    """Deploy to Railway"""
    print("\n🚂 Deploying to Railway...")
    print("1. Go to: https://railway.app")
    print("2. Sign up with GitHub")
    print("3. Click 'New Project'")
    print("4. Select 'Deploy from GitHub repo'")
    print("5. Choose your bike_maintenance repository")
    print("\nRailway will automatically deploy your app!")
    
    # Open Railway in browser
    try:
        webbrowser.open("https://railway.app")
    except:
        pass

def deploy_render():
    """Deploy to Render"""
    print("\n🎨 Deploying to Render...")
    print("1. Go to: https://render.com")
    print("2. Sign up with GitHub")
    print("3. Click 'New +' → 'Web Service'")
    print("4. Connect your GitHub repository")
    print("5. Configure:")
    print("   - Name: bike-maintenance-api")
    print("   - Environment: Python")
    print("   - Build Command: pip install -r requirements.txt")
    print("   - Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT")
    print("\nRender will automatically deploy your app!")
    
    # Open Render in browser
    try:
        webbrowser.open("https://render.com")
    except:
        pass

def deploy_heroku():
    """Deploy to Heroku"""
    print("\n🦸 Deploying to Heroku...")
    print("1. Install Heroku CLI: https://devcenter.heroku.com/articles/heroku-cli")
    print("2. Run these commands:")
    print("   heroku login")
    print("   heroku create your-bike-maintenance-app")
    print("   git push heroku main")
    print("\nYour app will be available at: https://your-bike-maintenance-app.herokuapp.com")

def show_deployment_options():
    """Show deployment options"""
    print_header()
    
    if not check_git_status():
        print("\n❌ Please fix the issues above before deploying")
        return
    
    print("Choose your deployment platform:")
    print("1. 🚂 Railway (Recommended - Easiest)")
    print("2. 🎨 Render (Great alternative)")
    print("3. 🦸 Heroku (Classic choice)")
    print("4. 📋 Show all options")
    print("5. ❌ Exit")
    
    while True:
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            deploy_railway()
            break
        elif choice == "2":
            deploy_render()
            break
        elif choice == "3":
            deploy_heroku()
            break
        elif choice == "4":
            show_all_options()
            break
        elif choice == "5":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-5.")

def show_all_options():
    """Show all deployment options"""
    print("\n" + "=" * 60)
    print("🌐 ALL DEPLOYMENT OPTIONS")
    print("=" * 60)
    
    platforms = [
        {
            "name": "Railway",
            "url": "https://railway.app",
            "pros": ["Free tier", "Auto-deploy", "Easy setup", "Good performance"],
            "cons": ["Limited free tier"]
        },
        {
            "name": "Render",
            "url": "https://render.com", 
            "pros": ["Free tier", "Auto-deploy", "Custom domains", "Good docs"],
            "cons": ["Sleeps after inactivity"]
        },
        {
            "name": "Heroku",
            "url": "https://heroku.com",
            "pros": ["Mature platform", "Great ecosystem", "Add-ons"],
            "cons": ["No free tier anymore", "Paid only"]
        },
        {
            "name": "Vercel",
            "url": "https://vercel.com",
            "pros": ["Free tier", "Fast deployment", "Edge functions"],
            "cons": ["Better for frontend", "Python support limited"]
        },
        {
            "name": "Netlify",
            "url": "https://netlify.com",
            "pros": ["Free tier", "Great for static sites"],
            "cons": ["Not ideal for APIs", "Better for frontend"]
        }
    ]
    
    for i, platform in enumerate(platforms, 1):
        print(f"\n{i}. {platform['name']}")
        print(f"   URL: {platform['url']}")
        print(f"   ✅ Pros: {', '.join(platform['pros'])}")
        print(f"   ❌ Cons: {', '.join(platform['cons'])}")
    
    print(f"\n💡 Recommendation: Start with Railway (#1) - it's the easiest!")

def main():
    """Main function"""
    if len(sys.argv) > 1:
        if sys.argv[1] == "railway":
            deploy_railway()
        elif sys.argv[1] == "render":
            deploy_render()
        elif sys.argv[1] == "heroku":
            deploy_heroku()
        else:
            show_deployment_options()
    else:
        show_deployment_options()

if __name__ == "__main__":
    main()
