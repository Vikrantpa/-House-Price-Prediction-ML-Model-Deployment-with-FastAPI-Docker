import pandas as pd
from sklearn.datasets import fetch_california_housing
import warnings
warnings.filterwarnings("ignore")

def preprocess_data():
    # Load dataset
    housing = fetch_california_housing()
    df = pd.DataFrame(housing.data, columns=housing.feature_names)
    df['PRICE'] = housing.target

    # Handle missing values (if any)
    df.fillna(df.mean(), inplace=True)

    # Save to CSV
    df.to_csv('data_california_housing.csv', index=False)
    print("✅ Data saved to data_california_housing.csv")

if __name__ == "__main__":
    preprocess_data()
