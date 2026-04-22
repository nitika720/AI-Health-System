import pandas as pd
from sklearn.ensemble import RandomForestClassifier

data = pd.read_csv("heart.csv")

X = data.drop("target", axis=1)
y = data["target"]

model = RandomForestClassifier()
model.fit(X, y)

def predict_heart(data_input):
    return model.predict([data_input])