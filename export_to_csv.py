import pandas as pd
import sqlite3
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def export_to_csv():
    """
    Export bike maintenance data from SQLite database to CSV files
    """
    try:
        # Connect to the SQLite database
        conn = sqlite3.connect('bike_maintenance.db')
        
        # Create output directory
        output_dir = Path('csv_data')
        output_dir.mkdir(exist_ok=True)
        
        logger.info("Exporting data to CSV files...")
        
        # Export bikes table
        bikes_df = pd.read_sql_query("SELECT * FROM bikes", conn)
        bikes_csv_path = output_dir / 'bikes.csv'
        bikes_df.to_csv(bikes_csv_path, index=False)
        logger.info(f"Exported {len(bikes_df)} bikes to {bikes_csv_path}")
        
        # Export rides table
        rides_df = pd.read_sql_query("SELECT * FROM rides", conn)
        rides_csv_path = output_dir / 'rides.csv'
        rides_df.to_csv(rides_csv_path, index=False)
        logger.info(f"Exported {len(rides_df)} rides to {rides_csv_path}")
        
        # Export maintenance_records table
        maintenance_df = pd.read_sql_query("SELECT * FROM maintenance_records", conn)
        maintenance_csv_path = output_dir / 'maintenance_records.csv'
        maintenance_df.to_csv(maintenance_csv_path, index=False)
        logger.info(f"Exported {len(maintenance_df)} maintenance records to {maintenance_csv_path}")
        
        # Create a combined dataset for ML training
        combined_query = """
        SELECT 
            b.bike_id,
            b.status,
            b.last_serviced_date,
            b.created_at,
            COUNT(r.ride_id) as total_rides,
            AVG(r.ride_duration) as avg_ride_duration,
            SUM(r.distance) as total_distance,
            AVG(r.avg_vibration) as avg_vibration,
            COUNT(CASE WHEN r.weather_condition = 'rainy' THEN 1 END) as rainy_rides,
            COUNT(m.record_id) as maintenance_count,
            MAX(m.maintenance_date) as last_maintenance_date
        FROM bikes b
        LEFT JOIN rides r ON b.bike_id = r.bike_id
        LEFT JOIN maintenance_records m ON b.bike_id = m.bike_id
        GROUP BY b.bike_id, b.status, b.last_serviced_date, b.created_at
        """
        
        combined_df = pd.read_sql_query(combined_query, conn)
        combined_csv_path = output_dir / 'combined_dataset.csv'
        combined_df.to_csv(combined_csv_path, index=False)
        logger.info(f"Exported combined dataset to {combined_csv_path}")
        
        # Create sample data preview
        sample_query = """
        SELECT 
            b.bike_id,
            b.status,
            COUNT(r.ride_id) as total_rides,
            AVG(r.avg_vibration) as avg_vibration,
            COUNT(m.record_id) as maintenance_count
        FROM bikes b
        LEFT JOIN rides r ON b.bike_id = r.bike_id
        LEFT JOIN maintenance_records m ON b.bike_id = m.bike_id
        GROUP BY b.bike_id, b.status
        LIMIT 10
        """
        
        sample_df = pd.read_sql_query(sample_query, conn)
        sample_csv_path = output_dir / 'sample_data.csv'
        sample_df.to_csv(sample_csv_path, index=False)
        logger.info(f"Exported sample data to {sample_csv_path}")
        
        conn.close()
        
        # Print summary
        print("\n" + "="*50)
        print("CSV EXPORT SUMMARY")
        print("="*50)
        print(f"📁 Output directory: {output_dir}")
        print(f"🚲 Bikes exported: {len(bikes_df)}")
        print(f"🚴 Rides exported: {len(rides_df)}")
        print(f"🔧 Maintenance records exported: {len(maintenance_df)}")
        print(f"📊 Combined dataset: {len(combined_df)} records")
        print(f"📋 Sample data: {len(sample_df)} records")
        print("\n📄 Generated CSV files:")
        for file in output_dir.glob('*.csv'):
            print(f"   - {file.name}")
        print("="*50)
        
    except Exception as e:
        logger.error(f"Error exporting data: {str(e)}")
        raise

if __name__ == "__main__":
    export_to_csv()
