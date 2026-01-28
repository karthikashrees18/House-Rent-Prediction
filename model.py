# model.py
# Import necessary libraries
import pandas as pd                          # For handling and manipulating data
from sklearn.linear_model import LinearRegression  # For creating a linear regression model
import joblib                                # For saving and loading trained models
import os                                    # For checking file existence

# Define the filename to store or load the trained model
MODEL_FILE = 'rent_model.joblib'

# Check if a trained model already exists
if os.path.exists(MODEL_FILE):
    # Load the existing model to avoid retraining
    model = joblib.load(MODEL_FILE)
else:
    # Create a sample dataset if the model does not exist
    data = {
        'Size_sqft': [500, 650, 800, 1000, 1200, 1500, 1800, 2000, 2200, 2500],
        'Bedrooms': [1, 1, 2, 2, 3, 3, 3, 4, 4, 5],
        'Distance_to_city_km': [15, 13, 10, 8, 6, 5, 4, 3, 2, 1],
        'Rent': [8000, 9500, 12000, 14000, 18000, 20000, 23000, 26000, 28000, 32000]
    }

    # Convert dictionary into a pandas DataFrame
    df = pd.DataFrame(data)

    # Define feature columns (independent variables)
    X = df[['Size_sqft', 'Bedrooms', 'Distance_to_city_km']]

    # Define target column (dependent variable)
    y = df['Rent']

    # Create a Linear Regression model instance
    model = LinearRegression()

    # Train (fit) the model using the dataset
    model.fit(X, y)

    # Save the trained model to a file for future use
    joblib.dump(model, MODEL_FILE)
    print("Model trained and saved!")

def predict_price(size_sqft: float, bedrooms: int, distance_km: float) -> float:
    """
    Predict the monthly rent based on size, number of bedrooms, and distance to city.

    Parameters:
        size_sqft (float): The size of the house/apartment in square feet.
        bedrooms (int): Number of bedrooms.
        distance_km (float): Distance of the property from the city center in kilometers.

    Returns:
        float: Predicted rent value.
    """
    # Predict rent using the trained model and return the result as a float
    return float(model.predict([[size_sqft, bedrooms, distance_km]])[0])
