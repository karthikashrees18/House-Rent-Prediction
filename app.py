# Import required libraries and modules
from flask import Flask, render_template, request  # Flask framework for creating the web app
from model import predict_price                    # Import the rent prediction function from model.py

# Initialize the Flask application
app = Flask(__name__)

# Define the route for the home page (GET request)
@app.route('/', methods=['GET'])
def home():
    """
    Renders the homepage (index.html) when the user visits the root URL.
    """
    return render_template('index.html')

# Define the route for prediction (POST request)
@app.route('/predict', methods=['POST'])
def predict():
    """
    Handles form submission from the webpage.
    Retrieves user input (size, bedrooms, distance),
    calls the prediction function, and returns the predicted rent.
    """
    try:
        # Get user inputs from the form and convert them to appropriate data types
        size = float(request.form.get('size', 0))          # Property size in square feet
        bedrooms = int(request.form.get('bedrooms', 0))    # Number of bedrooms
        distance = float(request.form.get('distance', 0))  # Distance to city in kilometers

    except ValueError:
        # Handle invalid input (non-numeric values)
        return render_template('index.html', error="Please enter valid numeric values.")

    # Call the prediction function to get estimated rent
    predicted = predict_price(size, bedrooms, distance)

    # Render the same page with the prediction result and user input values
    return render_template(
        'index.html',
        result=f"Estimated Rent: ₹{predicted:,.2f}",  # Display rent with commas and 2 decimal places
        size=size,
        bedrooms=bedrooms,
        distance=distance
    )

# Entry point for running the Flask app
if __name__ == '__main__':
    # Run the app in debug mode (auto-restarts on code changes)
    app.run(debug=True)
