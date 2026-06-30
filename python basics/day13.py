from sklearn.linear_model import LinearRegression

# Step 1: Data (marks vs result)
X = [[10], [20], [30], [40], [50]]   
y = [20, 40, 60, 80, 100]            

# Create model
model = LinearRegression()

# Train model
model.fit(X, y)

# Predict
prediction = model.predict([[25]])

print("Prediction:", prediction[0])

# Predict
prediction = model.predict([[70]])

print("Prediction:", prediction[0])