# train_model.py -- trains the model and saves it as model.pkl
# Run:  python train_model.py
# (On Render this runs automatically during the build.)

import joblib
from sklearn.linear_model import LinearRegression

# Features, in this fixed order: [hours_studied, attendance_percentage, previous_score]
X = [
    [1, 60, 40], [2, 65, 45], [2, 70, 55], [3, 75, 50], [3, 80, 60],
    [4, 70, 65], [4, 85, 60], [5, 80, 70], [5, 90, 65], [6, 85, 75],
    [6, 95, 70], [7, 90, 80], [8, 85, 75], [8, 95, 85], [9, 92, 90],
]
# Label: final marks of each student
y = [40, 43, 51, 50, 58, 60, 63, 66, 67, 75, 72, 80, 82, 85, 92]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model trained and saved as model.pkl")
print("Test prediction for [6, 85, 70]:", model.predict([[6, 85, 70]])[0])
