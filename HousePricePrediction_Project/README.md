# House Price Prediction Project

This project demonstrates a complete Linear Regression workflow for predicting house prices.

## Project Structure

```
HousePricePrediction_Project
├── data
│   └── housing_data.csv
├── screenshots
│   ├── prediction_output.png
│   └── simple_regression.png
├── src
│   └── house_price_predictor.py
├── requirements.txt
└── README.md
```

## What is included

- `data/housing_data.csv`: example house pricing dataset
- `src/house_price_predictor.py`: Python script that trains and evaluates Linear Regression models
- `requirements.txt`: required Python packages
- `screenshots/`: saved prediction plots

## Step-by-step instructions

1. Open Terminal and navigate to the project folder:

```bash
cd ~/HousePricePrediction_Project
```

2. Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```

3. Run the prediction script:

```bash
python3 src/house_price_predictor.py
```

4. View the saved charts in the `screenshots` folder:

- `prediction_output.png`
- `simple_regression.png`

## What the code does

- loads the dataset from `data/housing_data.csv`
- displays summary statistics and correlation matrix
- trains a Multiple Linear Regression model with features: `Area`, `Bedrooms`, `Bathrooms`, `Stories`, `Parking`
- calculates evaluation metrics: MAE, MSE, R²
- prints model intercept and coefficients
- saves an Actual vs Predicted plot
- trains a Simple Linear Regression model using just `Area`
- saves a regression line plot for the simple model

## Evaluation metrics explained

- **MAE (Mean Absolute Error)**: average magnitude of prediction errors
- **MSE (Mean Squared Error)**: average squared prediction error, penalizes larger mistakes
- **R² Score**: proportion of variance explained by the model, closer to 1 is better

## How to submit to GitHub

Initialize repository and push:

```bash
git init
git add .
git commit -m "Add Task 3 Linear Regression project"
git branch -M main
# replace with your GitHub repository URL
git remote add origin https://github.com/USERNAME/HousePricePrediction_Project.git
git push -u origin main
```

## Notes for task submission

- You can rename the project folder if your instructor requires a different name.
- Use a real dataset from Kaggle if required; this sample dataset is enough to run the code and validate the workflow.
- Add screenshots from the script outputs or from your own plot visualizations if requested.
