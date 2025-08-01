import pickle
import os

# Load model and vectorizer from the pickle file
model_path = os.path.join("model", "symptom_model.pkl")

# Ensure the file exists before loading
if not os.path.exists(model_path):
    raise FileNotFoundError(f"Model file not found at path: {model_path}")

# Load model and vectorizer
with open(model_path, "rb") as f:
    model, vectorizer = pickle.load(f)

# Prediction function
def predict_disease(symptom_text: str) -> str:
    """
    Predicts the disease based on the symptom text.
    
    Args:
        symptom_text (str): User input symptoms as text.

    Returns:
        str: Predicted disease label.
    """
    symptoms_vec = vectorizer.transform([symptom_text])
    prediction = model.predict(symptoms_vec)
    return prediction[0]
