"""
Database setup script for CyberBot learning module.
Run this script once to create the database and tables.
"""

import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def setup_database():
    """Create the database and tables for the CyberBot learning module"""
    
    # Connect to PostgreSQL server (default postgres database)
    try:
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            database='postgres',  # Connect to default postgres database first
            user=os.getenv('DB_USER', 'postgres'),
            password=os.getenv('DB_PASSWORD'),
            port=os.getenv('DB_PORT', '5432')
        )
        conn.autocommit = True
        cursor = conn.cursor()
        
        # Create the database if it doesn't exist
        db_name = os.getenv('DB_NAME', 'cyberbot')
        cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}'")
        if not cursor.fetchone():
            cursor.execute(f"CREATE DATABASE {db_name}")
            print(f"Database '{db_name}' created successfully!")
        else:
            print(f"Database '{db_name}' already exists!")
        
        cursor.close()
        conn.close()
        
        # Now connect to the created database and create tables
        from database import DatabaseManager
        db_manager = DatabaseManager()
        print("Database setup completed successfully!")
        
    except Exception as e:
        print(f"Error setting up database: {e}")
        raise

if __name__ == "__main__":
    setup_database()
