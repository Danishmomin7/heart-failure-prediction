## Getting Started - Heart Failure Prediction Frontend

### Step 1: Train the Model

Before running the web frontend, you must train the model first:

```bash
python main.py --csv "C:\Users\danish raju momin\Downloads\heart_failure.csv"
```

This will generate `heart_failure_model.pkl` which is required by the frontend.

### Step 2: Install Flask

Make sure Flask is installed:

```bash
pip install flask
```

Or install all requirements:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Web Application

```bash
python app.py
```

You should see output like:
```
WARNING in werkzeug: Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

### Step 4: Open in Browser

Navigate to:
```
http://localhost:5000
```

### How to Use the Frontend

1. **Enter Patient Information**: Fill in all the medical parameters
   - Age, Sex, Chest Pain Type, etc.

2. **Click Predict**: Submit the form to get a prediction

3. **View Results**: The prediction will show:
   - Risk Status (High Risk / Low Risk)
   - Heart Disease Probability (percentage)
   - Color-coded risk indicator

### Input Field Guide

| Field | Values | Example |
|-------|--------|---------|
| Age | 1-150 years | 45 |
| Sex | Male (M) / Female (F) | M |
| Chest Pain Type | ASY, ATA, NAP, TA | ASY |
| Resting BP | mmHg | 140 |
| Cholesterol | mg/dl | 289 |
| Fasting BS | 0 (No) / 1 (Yes) | 0 |
| Resting ECG | Normal, ST, LVH | Normal |
| Max HR | bpm | 172 |
| Exercise Angina | N (No) / Y (Yes) | N |
| Oldpeak | ST depression (0-10) | 0.0 |
| ST Slope | Up, Flat, Down | Up |

### Troubleshooting

**Error: "Model not found"**
- Run `python main.py` first to train and save the model

**Error: "Address already in use"**
- The port 5000 is busy. Kill the process or change the port in `app.py`:
  ```python
  app.run(debug=True, port=5001)  # Use port 5001 instead
  ```

**Frontend not loading**
- Make sure the `templates` and `static` folders exist with their files
- Check that Flask is properly installed
- Open browser console (F12) to see any JavaScript errors

### Stopping the Server

Press `CTRL+C` in the terminal to stop the Flask server.

### Production Deployment

For production use:
1. Change `debug=False` in `app.py`
2. Use a production WSGI server like Gunicorn:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```
3. Deploy on cloud services (Heroku, AWS, Azure, etc.)
