import pandas as pd
import os

# Load the CSV containing diet recommendations
diet_path = os.path.join("data", "disease_diet.csv")

# Check if file exists
if not os.path.exists(diet_path):
    raise FileNotFoundError(f"Diet CSV file not found at: {diet_path}")

# Read the CSV into a DataFrame
df_diet = pd.read_csv(diet_path)

def get_diet(disease_name: str) -> str:
    """
    Returns diet recommendation for the given disease.
    
    Args:
        disease_name (str): Name of the disease.

    Returns:
        str: Diet recommendation.
    """
    row = df_diet[df_diet['disease'].str.lower() == disease_name.lower()]
    if not row.empty:
        return row['diet'].values[0]
    return "No specific diet found."
