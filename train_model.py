import os
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load dataset
df = pd.read_csv('data/symptom_disease.csv')
X = df['symptoms']
y = df['disease']

# Convert symptoms into TF-IDF vectors
vectorizer = TfidfVectorizer(stop_words='english')
X_vec = vectorizer.fit_transform(X)

# Train a Random Forest model
model = RandomForestClassifier(random_state=42)
model.fit(X_vec, y)

# Ensure model directory exists
os.makedirs("model", exist_ok=True)

# Save model and vectorizer
with open("model/symptom_model.pkl", "wb") as f:
    pickle.dump((model, vectorizer), f)

print("Model trained and saved to model/symptom_model.pkl")
