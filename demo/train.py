import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

# Sample data
data = pd.DataFrame({
    'area': [1000, 1500, 2000, 2500],
    'bedrooms': [2, 3, 3, 4],
    'age': [5, 10, 3, 1],
    'price': [50, 70, 90, 120]
})

X = data[['area', 'bedrooms', 'age']]
y = data['price']

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model saved successfully")