import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

df = pd.read_csv('housing.csv').dropna()  # Load all columns and drop rows with missing values
print("Data loaded successfully.")

df = df.drop('ocean_proximity', axis=1)  # Drop the categorical column
X = df.drop('median_house_value', axis=1)
y = df['median_house_value']
print("Features and target variable separated.")

model = LinearRegression()
model.fit(X, y)
print("Model training completed.")

joblib.dump(model, 'model.joblib')
print("Model saved to 'model.joblib'.")