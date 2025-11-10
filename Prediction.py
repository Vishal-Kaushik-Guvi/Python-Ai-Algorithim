# Import libraries
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Step 1: Sample data (House size in sq.ft and Price in ₹ lakhs)
house_size = np.array([500, 1000, 1500, 2000, 2500]).reshape(-1, 1)
house_price = np.array([30, 50, 70, 90, 110])

# Step 2: Create a linear regression model
model = LinearRegression()

# Step 3: Train the model
model.fit(house_size, house_price)

# Step 4: Predict for a new house
new_house = np.array([[1800]])  # 1800 sq.ft
predicted_price = model.predict(new_house)

print(f"Predicted Price for 1800 sq.ft house: ₹{predicted_price[0]:.2f} lakhs")

# Step 5: Visualize the data and prediction
plt.scatter(house_size, house_price, color='blue', label='Actual Data')
plt.plot(house_size, model.predict(house_size), color='red', label='Prediction Line')
plt.scatter(new_house, predicted_price, color='green', label='Predicted House', s=100)
plt.xlabel("House Size (sq.ft)")
plt.ylabel("Price (in ₹ Lakhs)")
plt.title("House Price Prediction using Linear Regression")
plt.legend()
plt.show()
