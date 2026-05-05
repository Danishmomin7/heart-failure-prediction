## Database Guide - Heart Failure Prediction System

### Overview

The Heart Failure Prediction System uses **SQLite** as its database backend to store prediction history, patient information, and results. SQLite is a lightweight, file-based database that requires no separate server installation.

### Database File

- **Location**: `heart_failure_predictions.db` (in the project root)
- **Type**: SQLite 3
- **Auto-creation**: The database is automatically created when you first run `app.py`

### Database Tables

#### PredictionHistory Table

Stores complete information about each prediction made through the web interface.

**Columns:**
```
id              - Integer (Primary Key)
timestamp       - DateTime (auto-generated)
age             - Integer
sex             - String ('M' or 'F')
chest_pain_type - String ('ASY', 'ATA', 'NAP', 'TA')
resting_bp      - Integer
cholesterol     - Integer
fasting_bs      - Integer (0 or 1)
resting_ecg     - String ('Normal', 'ST', 'LVH')
max_hr          - Integer
exercise_angina - String ('N' or 'Y')
oldpeak         - Float
st_slope        - String ('Up', 'Flat', 'Down')
prediction      - Integer (0 or 1)
probability     - Float (0-100)
risk_status     - String ('Low Risk' or 'High Risk')
```

### Using the Database

#### Viewing Records

Access the **History page** from the web interface:
1. Go to `http://localhost:5000`
2. Click the **"View History"** button in the header
3. View all predictions with statistics:
   - Total predictions made
   - High risk cases count
   - Low risk cases count

#### Data Display

The history page displays:
- **Date & Time**: When the prediction was made
- **Patient Info**: Age, Sex, Chest Pain Type, Max Heart Rate
- **Probability**: Heart disease probability percentage
- **Risk Status**: High Risk or Low Risk classification
- **Action**: Delete button to remove individual records

#### Managing Records

**Delete a Single Record:**
1. Navigate to the History page
2. Find the record to delete
3. Click the "Delete" button
4. Confirm the deletion

**API Endpoints:**

```
GET  /api/history           - Get all predictions (returns JSON)
DELETE /api/history/<id>    - Delete a specific prediction
```

Example API usage:
```bash
# Get all predictions
curl http://localhost:5000/api/history

# Delete prediction with ID 1
curl -X DELETE http://localhost:5000/api/history/1
```

### Database Initialization

The database is automatically created when Flask starts. To manually initialize:

```bash
python init_db.py
```

This script:
- Creates the `heart_failure_predictions.db` file
- Sets up the `prediction_history` table
- Initializes all required columns

### Accessing the Database Directly

If you need to query the database directly, you can use SQLite tools:

#### Using Python:
```python
import sqlite3

conn = sqlite3.connect('heart_failure_predictions.db')
cursor = conn.cursor()

# Get all predictions
cursor.execute('SELECT * FROM prediction_history')
records = cursor.fetchall()

for record in records:
    print(record)

conn.close()
```

#### Using SQLite CLI:
```bash
sqlite3 heart_failure_predictions.db

# Inside SQLite prompt:
sqlite> SELECT * FROM prediction_history;
sqlite> SELECT COUNT(*) FROM prediction_history WHERE risk_status = 'High Risk';
sqlite> .quit
```

### Useful Queries

#### Count total predictions:
```sql
SELECT COUNT(*) as total_predictions FROM prediction_history;
```

#### Count by risk status:
```sql
SELECT risk_status, COUNT(*) as count 
FROM prediction_history 
GROUP BY risk_status;
```

#### Get predictions for a specific age range:
```sql
SELECT * FROM prediction_history 
WHERE age BETWEEN 40 AND 60 
ORDER BY timestamp DESC;
```

#### Get high-risk predictions:
```sql
SELECT * FROM prediction_history 
WHERE risk_status = 'High Risk' 
ORDER BY probability DESC;
```

#### Get recent predictions (last 7 days):
```sql
SELECT * FROM prediction_history 
WHERE datetime(timestamp) >= datetime('now', '-7 days')
ORDER BY timestamp DESC;
```

#### Get average probability by sex:
```sql
SELECT sex, AVG(probability) as avg_probability 
FROM prediction_history 
GROUP BY sex;
```

### Database Backup

To backup your database:

```bash
# Simple file copy
cp heart_failure_predictions.db heart_failure_predictions_backup.db

# Or using Python
import shutil
shutil.copy('heart_failure_predictions.db', 'heart_failure_predictions_backup.db')
```

### Database Restoration

To restore from backup:

```bash
cp heart_failure_predictions_backup.db heart_failure_predictions.db
```

### Data Export

To export predictions to CSV:

```python
import sqlite3
import csv

conn = sqlite3.connect('heart_failure_predictions.db')
cursor = conn.cursor()

cursor.execute('SELECT * FROM prediction_history')
rows = cursor.fetchall()

with open('predictions_export.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['ID', 'Timestamp', 'Age', 'Sex', 'Risk Status', 'Probability'])
    for row in rows:
        writer.writerow(row)

conn.close()
```

### Database Cleanup

To clear all prediction history:

```python
import sqlite3

conn = sqlite3.connect('heart_failure_predictions.db')
cursor = conn.cursor()

cursor.execute('DELETE FROM prediction_history')
conn.commit()

print("All records deleted")
conn.close()
```

Or using the web interface:
- Navigate to History page
- Delete records individually using the Delete buttons

### Performance Tips

1. **Regular Backups**: Back up your database regularly
2. **Archive Old Data**: Consider archiving or exporting old predictions
3. **Database Size**: SQLite is suitable for thousands of records
4. **For Large Scale**: Consider PostgreSQL or MySQL for production with large datasets

### Troubleshooting

**Database locked error:**
- Ensure Flask app is not running when modifying database
- Close all SQLite connections before accessing the file

**Permission denied:**
- Ensure the project folder has write permissions
- Check file ownership on Linux/Mac

**Database corruption:**
- Delete `heart_failure_predictions.db`
- Run `python init_db.py` to recreate
- Note: This will lose all historical data

### Migration to Production

For production deployment:

1. Use **PostgreSQL** instead of SQLite
2. Update connection string in `app.py`:
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:password@localhost/db_name'
   ```
3. Use connection pooling
4. Enable database replication/backup
5. Set up automated backups

### References

- SQLite Documentation: https://www.sqlite.org/docs.html
- SQLAlchemy ORM: https://docs.sqlalchemy.org/
- Flask-SQLAlchemy: https://flask-sqlalchemy.palletsprojects.com/
