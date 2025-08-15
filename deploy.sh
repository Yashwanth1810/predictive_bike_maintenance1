#!/bin/bash

# Bike Maintenance API Deployment Script
set -e

echo "🚀 Starting Bike Maintenance API Deployment..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    print_error "Docker is not installed. Please install Docker first."
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    print_error "Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    print_warning ".env file not found. Creating from template..."
    cp env.example .env
    print_status "Please edit .env file with your configuration before continuing."
    read -p "Press Enter after editing .env file..."
fi

# Build and start services
print_status "Building Docker images..."
docker-compose build

print_status "Starting services..."
docker-compose up -d

# Wait for services to be ready
print_status "Waiting for services to be ready..."
sleep 10

# Check if API is responding
print_status "Checking API health..."
for i in {1..30}; do
    if curl -f http://localhost:8000/health &> /dev/null; then
        print_status "✅ API is healthy and responding!"
        break
    fi
    if [ $i -eq 30 ]; then
        print_error "❌ API failed to start within 30 seconds"
        docker-compose logs api
        exit 1
    fi
    sleep 1
done

print_status "🎉 Deployment completed successfully!"
echo ""
echo "📡 API is available at: http://localhost:8000"
echo "📚 API Documentation: http://localhost:8000/docs"
echo "🔍 Interactive docs: http://localhost:8000/redoc"
echo ""
echo "📋 Useful commands:"
echo "  View logs: docker-compose logs -f"
echo "  Stop services: docker-compose down"
echo "  Restart services: docker-compose restart"
echo "  Update and redeploy: ./deploy.sh"
