# Import libraries
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Sample data (marks in two subjects and result)
# 1 = Pass, 0 = Fail
X = [
    [35, 40],
    [90, 85],
    [25, 30],
    [70, 60],
    [50, 45],
    [85, 95],
    [40, 35],
    [55, 60],
    [20, 25],
    [95, 90]
]

y = [0, 1, 0, 1, 1, 1, 0, 1, 0, 1]  # Target values (result)

# Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

# Create and train the model
model = LogisticRegression()
model.fit(X_train, y_train)

# Predict results
y_pred = model.predict(X_test)

# Evaluate accuracy
acc = accuracy_score(y_test, y_pred)
print(f"Model Accuracy: {acc * 100:.2f}%")

# Test on new data
new_student = [[45, 50]]  # Example: marks in subject1=45, subject2=50
prediction = model.predict(new_student)

if prediction[0] == 1:
    print("Predicted Result: Pass ✅")
else:
    print("Predicted Result: Fail ❌")
