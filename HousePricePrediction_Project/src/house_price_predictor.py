import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def load_data(csv_path: str) -> pd.DataFrame:
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Dataset not found: {csv_path}")

    df = pd.read_csv(csv_path)
    return df


def describe_data(df: pd.DataFrame) -> None:
    print("DATASET PREVIEW")
    print(df.head(), end="\n\n")
    print("DATASET DESCRIPTION")
    print(df.describe(), end="\n\n")
    print("FEATURE CORRELATION")
    print(df.corr(), end="\n\n")


def train_and_evaluate(X: pd.DataFrame, y: pd.Series) -> tuple[LinearRegression, np.ndarray, float, float, float]:
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    print("MODEL EVALUATION")
    print(f"Features: {list(X.columns)}")
    print(f"MAE: {mae:.2f}")
    print(f"MSE: {mse:.2f}")
    print(f"R2 Score: {r2:.4f}\n")

    print("MODEL PARAMETERS")
    print(f"Intercept: {model.intercept_:.2f}")
    for feature, coef in zip(X.columns, model.coef_):
        print(f"{feature}: {coef:.2f}")
    print()

    return model, y_test, y_pred, mae, r2


def plot_actual_vs_predicted(y_test: pd.Series, y_pred: np.ndarray, output_path: str) -> None:
    plt.figure(figsize=(8, 6))
    plt.scatter(y_test, y_pred, color="blue", edgecolor="k")
    plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], color="red", linewidth=2)
    plt.xlabel("Actual Price")
    plt.ylabel("Predicted Price")
    plt.title("Actual vs Predicted House Prices")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Saved plot to: {output_path}\n")


def run_simple_regression(df: pd.DataFrame, output_path: str) -> None:
    single_feature = "Area"
    X = df[[single_feature]]
    y = df["Price"]

    model = LinearRegression()
    model.fit(X, y)
    y_pred = model.predict(X)

    plt.figure(figsize=(8, 6))
    plt.scatter(X, y, color="green", label="Data points")
    plt.plot(X, y_pred, color="red", linewidth=2, label="Regression line")
    plt.xlabel(single_feature)
    plt.ylabel("Price")
    plt.title("Simple Linear Regression: Price vs Area")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
    print(f"Saved simple regression plot to: {output_path}\n")

    print("SIMPLE LINEAR REGRESSION PARAMETERS")
    print(f"Intercept: {model.intercept_:.2f}")
    print(f"Coefficient ({single_feature}): {model.coef_[0]:.2f}\n")


def main() -> None:
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(project_root, "data", "housing_data.csv")
    output_chart = os.path.join(project_root, "screenshots", "prediction_output.png")
    simple_chart = os.path.join(project_root, "screenshots", "simple_regression.png")

    os.makedirs(os.path.join(project_root, "screenshots"), exist_ok=True)

    df = load_data(data_path)
    describe_data(df)

    # Multiple Linear Regression with selected features
    X_multi = df[["Area", "Bedrooms", "Bathrooms", "Stories", "Parking"]]
    y = df["Price"]

    model, y_test, y_pred, mae, r2 = train_and_evaluate(X_multi, y)
    plot_actual_vs_predicted(y_test, y_pred, output_chart)

    # Simple Linear Regression using only area
    run_simple_regression(df, simple_chart)


if __name__ == "__main__":
    main()
