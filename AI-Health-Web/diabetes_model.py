import pandas as pd
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("diabetes.csv")

X = data.drop("Outcome", axis=1)
y = data["Outcome"]

model = RandomForestClassifier()
model.fit(X, y)

def predict_diabetes(data_input):
    return model.predict([data_input])