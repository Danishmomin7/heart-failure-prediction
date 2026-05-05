"""
Database initialization script for Heart Failure Prediction System.
Run this before starting the Flask app if you need to reset the database.
"""

from app import app, db

if __name__ == '__main__':
    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("Database initialized successfully!")
        print("Database file: heart_failure_predictions.db")
