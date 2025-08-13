import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import pickle
import os

def train_model():
    # Load data
    data_path = 'data_california_housing.csv'  # ✅ updated filename
    if not os.path.exists(data_path):
        raise FileNotFoundError(f"{data_path} not found. Please run your preprocessing script first.")
    
    df = pd.read_csv(data_path)
    X = df.drop('PRICE', axis=1)
    y = df['PRICE']
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Train model
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Evaluate model
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    
    # Save model locally
    os.makedirs('model_1', exist_ok=True)
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)
    
    print(f"✅ Model trained. MSE: {mse:.4f}")

if __name__ == "__main__":
    train_model()
