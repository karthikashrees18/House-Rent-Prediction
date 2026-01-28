# PredictNest – House Rent Prediction

**PredictNest** is a web application that predicts monthly house rent based on property size, number of bedrooms, and distance from the city center using a **Linear Regression** machine learning model.  

---

## 🛠 Technologies Used
- **Python** – Core programming language  
- **Flask** – Web framework for backend and frontend integration  
- **Pandas** – Data handling and preprocessing  
- **scikit-learn** – Machine learning model creation and training  
- **Joblib** – Saving and loading trained models efficiently  
- **HTML/CSS** – Frontend user interface  

---

## 💡 Features
- Predicts monthly rent based on user inputs (size in sqft, bedrooms, distance to city).  
- Real-time predictions through an interactive web interface.  
- Handles invalid inputs gracefully with error messages.  
- Stores trained machine learning model for efficient reuse.  

---

## 📂 Project Structure
PredictNest/
│
├── model.py # Trains Linear Regression model and defines predict_price function
├── app.py # Flask application for web interface and handling user input
├── templates/
│ └── index.html # HTML page for user input and displaying results
├── rent_model.joblib # Saved trained model (generated after first run)
└── requirements.txt # List of dependencies


---

## 🚀 How to Run
1. **Clone the repository**  
```bash
git clone https://github.com/yourusername/PredictNest.git
cd PredictNest

Install dependencies
pip install -r requirements.txt


Run the Flask app
python app.py


Open the app in your browser
Go to http://127.0.0.1:5000

Enter property details (Size, Bedrooms, Distance) and get the predicted rent.
