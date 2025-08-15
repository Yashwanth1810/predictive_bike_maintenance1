#!/usr/bin/env python3
"""
Setup script for Bike Maintenance API
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 11):
        print("❌ Python 3.11+ is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"✅ Python version {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def create_virtual_environment():
    """Create virtual environment"""
    if os.path.exists("venv"):
        print("✅ Virtual environment already exists")
        return True
    
    return run_command("python -m venv venv", "Creating virtual environment")

def install_dependencies():
    """Install required dependencies"""
    # Determine the correct pip command based on OS
    if platform.system() == "Windows":
        pip_cmd = "venv\\Scripts\\pip"
    else:
        pip_cmd = "venv/bin/pip"
    
    return run_command(f"{pip_cmd} install -r requirements.txt", "Installing dependencies")

def setup_environment():
    """Setup environment file"""
    if os.path.exists(".env"):
        print("✅ Environment file already exists")
        return True
    
    if os.path.exists("env.example"):
        import shutil
        shutil.copy("env.example", ".env")
        print("✅ Environment file created from template")
        print("📝 Please edit .env file with your configuration")
        return True
    else:
        print("⚠️  env.example not found, creating basic .env file")
        with open(".env", "w") as f:
            f.write("# Bike Maintenance API Environment Variables\n")
            f.write("ENVIRONMENT=development\n")
            f.write("DEBUG=True\n")
            f.write("LOG_LEVEL=INFO\n")
        return True

def main():
    """Main setup function"""
    print("🚀 Bike Maintenance API Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    if not create_virtual_environment():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Setup environment
    if not setup_environment():
        sys.exit(1)
    
    print("\n" + "=" * 40)
    print("🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Activate virtual environment:")
    if platform.system() == "Windows":
        print("   venv\\Scripts\\activate")
    else:
        print("   source venv/bin/activate")
    
    print("2. Edit .env file with your configuration")
    print("3. Start the server:")
    print("   python start_server.py")
    print("4. Test the deployment:")
    print("   python test_deployment.py")
    
    print("\n📚 For more information, see:")
    print("   - SIMPLE_DEPLOYMENT.md (for deployment without Docker)")
    print("   - DEPLOYMENT.md (for Docker and cloud deployment)")
    print("   - README.md (for project overview)")

if __name__ == "__main__":
    main()
