AI Health Bot is a machine learning-powered web application that predicts health conditions based on user-provided data. The system leverages a PyTorch neural network backend and a Streamlit frontend to provide interactive predictions.

Table of Contents

Features

Project Structure

Installation

Usage

API Documentation

Contributing

License

Features

Upload CSV files with patient/feature data.

Predict health conditions using a trained PyTorch model.

Interactive web interface with Streamlit.

REST API endpoint for programmatic predictions.

Default dataset included for testing.

Project Structure
AI_Health_Bot/
│
├─ app/
│   ├─ streamlit_app.py       # Streamlit frontend
│   ├─ api.py                 # FastAPI backend
│
├─ data/
│   ├─ raw/
│   │   └─ health_data.csv    # Raw input data
│   └─ processed/
│       └─ featured.csv       # Processed dataset for default use
│
├─ models/
│   └─ health_model.pth       # Trained PyTorch model
│
└─ README.md                  # Project documentation

Installation

Clone the repository:

git clone <your-repo-link>
cd AI_Health_Bot


Create a virtual environment:

python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows


Install dependencies:

pip install -r requirements.txt


Make sure your project folder contains:

models/health_model.pth

data/processed/featured.csv

data/raw/health_data.csv

Usage
1. Start FastAPI Backend
uvicorn main:app --reload


The API will be available at:
http://127.0.0.1:8000

2. Start Streamlit Frontend
streamlit run app.py


You can now interact with the AI Health Bot via your browser.

API Documentation

GET /

Description: Check if the API is running

Returns: {"message": "AI Health Bot API is running"}

POST /predict

Description: Predict health condition for input features

Request Body:

{
  "data": [feature1, feature2, feature3, feature4, feature5]
}


Response:

{
  "Predicted_condition": 0.85
}
