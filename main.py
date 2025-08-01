from fastapi import FastAPI
from pydantic import BaseModel
from utils.predictor import predict_disease
from generate_report import generate_medical_report
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()

# Enable CORS (for frontend support if needed)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create static folder if it doesn't exist
if not os.path.exists("static"):
    os.makedirs("static")

# Mount static files to serve PDF
app.mount("/static", StaticFiles(directory="static"), name="static")

# Request body structure
class ReportRequest(BaseModel):
    name: str
    age: int
    symptoms: str
    diet: str
    precautions: str

# POST endpoint to handle disease prediction + PDF generation
@app.post("/generate-report")
def create_report(data: ReportRequest):
    # Step 1: Predict disease using model
    predicted_disease = predict_disease(data.symptoms)

    # Step 2: Generate medical report PDF
    filename = generate_medical_report(
        name=data.name,
        age=data.age,
        symptoms=data.symptoms,
        diagnosis=predicted_disease,
        diet=data.diet,
        precautions=data.precautions
    )

    # Step 3: Return response with download link
    return {
        "message": "Medical report generated successfully",
        "predicted_disease": predicted_disease,
        "report_path": f"/static/{filename}"
    }
