#!/usr/bin/env python3
"""
Start script for the Bike Maintenance Prediction API
"""

import uvicorn
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    logger.info("🚀 Starting Bike Maintenance Prediction API Server...")
    logger.info("📡 Server will be available at: http://localhost:8000")
    logger.info("📚 API Documentation: http://localhost:8000/docs")
    logger.info("🔍 Interactive API docs: http://localhost:8000/redoc")
    logger.info("⏹️  Press Ctrl+C to stop the server")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
