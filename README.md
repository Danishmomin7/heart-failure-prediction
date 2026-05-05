# Heart Failure Prediction Project

This project demonstrates a machine learning pipeline for predicting heart disease using the provided `heart_failure.csv` dataset, with both a command-line interface and a web-based frontend.

## Features

- **Machine Learning Pipeline**: Trains a Random Forest classifier on heart disease data
- **Data Preprocessing**: Handles numeric and categorical features with proper scaling and encoding
- **Model Evaluation**: Reports accuracy, ROC AUC, classification report, and confusion matrix
- **Web Frontend**: Interactive web interface for making predictions on new patient data
- **REST API**: Flask-based API for predictions
- **SQLite Database**: Stores all prediction history with patient details and results
- **Prediction History**: View, analyze, and manage past predictions

## Dataset

The dataset contains 918 patient records with 12 features:
- Age, Sex, ChestPainType, RestingBP, Cholesterol, FastingBS, RestingECG
- MaxHR, ExerciseAngina, Oldpeak, ST_Slope, HeartDisease (target)

## Installation

1. Place `heart_failure.csv` in the project folder.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Train the Model

```bash
python main.py --csv "C:\Users\danish raju momin\Downloads\heart_failure.csv"
```

This will:
- Load and display dataset summary
- Train a Random Forest classifier
- Print model performance metrics
- Save the trained model to `heart_failure_model.pkl`

### Run the Web Frontend

```bash
python app.py
```

Then open your browser and navigate to:
```
http://localhost:5000
```

The web interface allows you to:
- Enter patient medical information
- Get real-time heart disease risk predictions
- View probability scores and risk classification
- **View prediction history** - Click "View History" to see all past predictions
- **Manage records** - Delete individual records or clear prediction history

## Project Structure

```
e:\heart failure prediction\
├── main.py                          # Model training script
├── app.py                           # Flask web application
├── models.py                        # SQLAlchemy database models
├── init_db.py                       # Database initialization script
├── requirements.txt                 # Python dependencies
├── README.md                        # Project documentation
├── FRONTEND_SETUP.md               # Frontend setup guide
├── heart_failure_model.pkl          # Trained model (generated after training)
├── heart_failure_predictions.db     # SQLite database (auto-created)
├── templates/
│   ├── index.html                  # Prediction form page
│   └── history.html                # Prediction history page
└── static/
    ├── style.css                   # Styling
    └── script.js                   # Frontend logic
```

## Database

The system uses **SQLite** to store prediction history:

- **Database File**: `heart_failure_predictions.db` (auto-created)
- **Table**: `prediction_history` stores all predictions with patient details
- **Features**:
  - Automatic timestamping of predictions
  - Complete patient information storage
  - Prediction results and risk assessment
  - View history with statistics
  - Delete individual records

### Database Schema

```python
PredictionHistory:
  - id: Integer (primary key)
  - timestamp: DateTime
  - age, sex, chest_pain_type, resting_bp, cholesterol, etc.
  - prediction: 0 (Low Risk) or 1 (High Risk)
  - probability: Float (0-100)
  - risk_status: String (Low Risk / High Risk)
```

## Model Performance

- **Accuracy**: ~89.67%
- **ROC AUC**: ~0.9387
- Trained on 80/20 train-test split with stratification

## Notes

- The model prediction is for educational purposes only
- Always consult a healthcare professional for medical diagnosis
- Requires Python 3.8+
- Flask runs in debug mode by default (change for production)

## Future Improvements

- Add data validation and error handling
- Deploy on cloud platforms (AWS, Azure, Heroku)
- Add user authentication and multi-user support
- Implement advanced analytics on prediction data
- Add model explainability (SHAP values)
- Export prediction data to CSV/PDF
- Add database backup functionality
