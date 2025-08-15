#!/usr/bin/env python3
"""
Production startup script for Bike Maintenance API
"""

import uvicorn
import logging
import os
import sys
from pathlib import Path

# Configure logging for production
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bike_maintenance.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

def main():
    """Start the production server"""
    logger.info("🚀 Starting Bike Maintenance API in Production Mode...")
    
    # Get configuration from environment or use defaults
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", "8000"))
    workers = int(os.getenv("WORKERS", "1"))
    log_level = os.getenv("LOG_LEVEL", "info")
    
    logger.info(f"📡 Server will be available at: http://{host}:{port}")
    logger.info(f"📚 API Documentation: http://{host}:{port}/docs")
    logger.info(f"🔍 Interactive API docs: http://{host}:{port}/redoc")
    logger.info(f"🏥 Health Check: http://{host}:{port}/health")
    
    if workers > 1:
        logger.info(f"🔄 Running with {workers} workers")
        # For multiple workers, use gunicorn-style approach
        uvicorn.run(
            "main:app",
            host=host,
            port=port,
            workers=workers,
            log_level=log_level,
            access_log=True
        )
    else:
        logger.info("🔄 Running with single worker")
        uvicorn.run(
            "main:app",
            host=host,
            port=port,
            log_level=log_level,
            access_log=True
        )

if __name__ == "__main__":
    main()
