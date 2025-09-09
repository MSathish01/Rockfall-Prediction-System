# AI-Based Rockfall Prediction and Alert System MVP

## Overview
This is a hackathon-ready MVP for predicting rockfall risks in open-pit mines using simulated sensor data, machine learning, and real-time alerts.

## Features
- 🎯 **Real-time Risk Prediction**: ML model predicts Low/Medium/High risk levels
- 📊 **Live Dashboard**: React.js dashboard with real-time charts and data tables
- 🚨 **Alert System**: Automatic alerts for High risk situations
- 📡 **Data Simulation**: Synthetic sensor data generator for demo purposes
- 🔄 **Live Updates**: Auto-refreshing dashboard with streaming data

## Quick Start

### 1. Setup Environment
```bash
# Clone or create the project
cd rockfall-mvp

# Create Python virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install Python dependencies
pip install -r requirements.txt
```

### 2. Generate Data and Train Model
```bash
cd backend
python simulate_dataset.py    # Creates synthetic data
python train_model.py        # Trains ML model
python quick_test.py         # Tests the model
```

### 3. Start Backend API
```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

### 4. Start Frontend (New Terminal)
```bash
cd frontend
npm install
npm run dev
```

### 5. Start Data Simulator (New Terminal)
```bash
cd backend
python stream_simulator.py
```

### 6. View Dashboard
Open http://localhost:5173 in your browser

## Demo Script
Run `python demo_script.py` for an automated demo showcasing all features.

## Environment Variables
Copy `.env.example` to `.env` and configure:
- `TWILIO_ACCOUNT_SID`: Twilio account SID (optional)
- `TWILIO_AUTH_TOKEN`: Twilio auth token (optional)
- `TWILIO_PHONE_FROM`: Twilio phone number (optional)
- `TWILIO_PHONE_TO`: Alert recipient phone (optional)
- `MONGODB_URI`: MongoDB connection string (optional)

## Tech Stack
- **Backend**: FastAPI, scikit-learn, pandas
- **Frontend**: React.js, Vite, Chart.js, Tailwind CSS
- **ML**: RandomForest Classifier
- **Deployment**: Railway/Heroku (backend), Vercel/Netlify (frontend)

## API Endpoints
- `POST /predict`: Predict risk from sensor data
- `POST /ingest`: Ingest streaming data with prediction
- `GET /latest`: Get recent predictions for dashboard

## Project Structure Details
- `backend/`: Python FastAPI server and ML components
- `frontend/`: React.js dashboard application
- `data/`: Generated synthetic datasets
- `models/`: Trained ML models
- `deployment/`: Deployment guides and configurations
