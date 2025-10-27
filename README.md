# 🌾 Crop Recommendation System

A machine learning-powered web application that recommends the most suitable crop based on soil and climate conditions.

## 🌟 Features

- **Easy-to-use Interface**: Simple Streamlit web interface for inputting parameters
- **Accurate Predictions**: Machine learning model trained to predict optimal crops
- **Comprehensive Input Parameters**:
  - Nitrogen (N)
  - Phosphorus (P)
  - Potassium (K)
  - Temperature (°C)
  - Humidity (%)
  - Soil pH
  - Rainfall (mm)

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/crop_pred.git
cd crop_pred
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

### Running the Application

Run the Streamlit app:
```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📖 Usage

1. Enter the following parameters:
   - **Nitrogen**: Amount of nitrogen in the soil (0-140)
   - **Phosphorus**: Amount of phosphorus in the soil (5-145)
   - **Potassium**: Amount of potassium in the soil (5-205)
   - **Temperature**: Average temperature in °C (8.0-45.0)
   - **Humidity**: Humidity percentage (20.0-100.0)
   - **Soil pH**: pH level of the soil (3.5-9.5)
   - **Rainfall**: Annual rainfall in mm (20.0-300.0)

2. Click the **Predict** button to get crop recommendations

3. View your recommended crop!

## 🧠 Technology Stack

- **Streamlit**: Web application framework
- **Scikit-learn**: Machine learning library
- **Pandas**: Data manipulation
- **NumPy**: Numerical computing
- **Joblib**: Model serialization

## 📁 Project Structure

```
crop_pred/
├── app.py                  # Main Streamlit application
├── best_crop_model.pkl     # Trained ML model
├── label_encoder.pkl       # Label encoder for crop names
├── scaler.pkl              # Feature scaler
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Author

Created with ❤️ for sustainable agriculture
