# House Price Prediction using Linear Regression

## 📌 Project Overview

This project demonstrates the implementation of Simple and Multiple Linear Regression using Python and Scikit-learn to predict house prices based on various house features such as area, number of bedrooms, and number of bathrooms.

The objective is to understand regression modeling, evaluate model performance, and interpret the results.

---

## 🎯 Objective

- Build a Linear Regression model.
- Predict house prices using historical housing data.
- Evaluate model performance using regression metrics.
- Visualize actual vs predicted values.
- Interpret model coefficients.

---

## 🛠 Technologies Used

- Python 3
- Pandas
- NumPy
- Matplotlib
- Scikit-learn

---

## 📂 Project Structure

```text
HousePricePrediction
│
├── data
│   └── housing_data.csv
│
├── house_price_predictor.py
│
├── screenshots
│   ├── output1.png
│   └── output2.png
│
├── requirements.txt
│
└── README.md
```

---

## 📊 Dataset

The dataset contains housing-related information such as:

- Area
- Bedrooms
- Bathrooms
- Stories
- Parking
- Price

Target Variable:

- Price

Features:

- Area
- Bedrooms
- Bathrooms
- Stories
- Parking

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/HousePricePrediction.git
```

Move into the project directory:

```bash
cd HousePricePrediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Or:

```bash
python3 -m pip install -r requirements.txt
```

---

## ▶️ Running the Project

Execute the program:

```bash
python3 house_price_predictor.py
```

---

## 🔍 Steps Performed

### 1. Data Loading

The dataset is loaded using Pandas.

```python
df = pd.read_csv("data/housing_data.csv")
```

### 2. Data Preprocessing

- Select features
- Separate target variable
- Handle missing values if required

### 3. Train-Test Split

Dataset is divided into:

- Training Set (80%)
- Testing Set (20%)

### 4. Model Training

Linear Regression model is trained using:

```python
LinearRegression()
```

### 5. Prediction

The trained model predicts house prices for test data.

### 6. Evaluation

Model performance is measured using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- R² Score

### 7. Visualization

A scatter plot is generated to compare:

- Actual Prices
- Predicted Prices

---

## 📈 Evaluation Metrics

### Mean Absolute Error (MAE)

Measures average prediction error.

### Mean Squared Error (MSE)

Measures squared prediction error and penalizes larger errors.

### R² Score

Measures how well the model explains the variance in the data.

Interpretation:

| R² Score | Performance |
|-----------|-------------|
| 1.0 | Perfect Fit |
| > 0.8 | Very Good |
| > 0.6 | Good |
| < 0.5 | Needs Improvement |

---

## 🧠 Linear Regression Formula

y = β₀ + β₁x₁ + β₂x₂ + ... + βₙxₙ

Where:

- y = Predicted House Price
- β₀ = Intercept
- β₁...βₙ = Coefficients
- x₁...xₙ = Input Features

---

## 📋 Results

Example Output:

```text
MAE = 245000

MSE = 185000000

R² Score = 0.86
```

Note: Results may vary depending on the dataset used.

---

## 📸 Screenshots

Add screenshots of:

1. Program Output
2. Scatter Plot
3. Dataset Preview

Store them inside:

```text
screenshots/
```

---

## 📚 Key Learnings

- Understanding Linear Regression
- Feature Selection
- Data Splitting
- Model Training
- Model Evaluation
- Performance Metrics
- Data Visualization

---

## ❓ Interview Questions Covered

- What assumptions does Linear Regression make?
- How do you interpret coefficients?
- What is R² score?
- Difference between MAE and MSE?
- What is multicollinearity?
- Simple vs Multiple Regression?
- Can Linear Regression be used for classification?
- What happens if assumptions are violated?

---

## 🚀 Future Improvements

- Feature Engineering
- Outlier Detection
- Polynomial Regression
- Ridge Regression
- Lasso Regression
- Hyperparameter Tuning

---

## 👨‍💻 Author

Tarun

AI & ML Internship Task 3

House Price Prediction using Linear Regression
