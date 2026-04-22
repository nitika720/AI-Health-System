from flask import Flask, render_template, request, redirect, session
from diabetes_model import predict_diabetes
from heart_model import predict_heart
import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "secret123"


# ---------------- LOGIN CHECK ----------------
def check_login(username, password):
    with open("users.txt", "r") as f:
        for line in f:
            u, p = line.strip().split(",")
            if u == username and p == password:
                return True
    return False


# ---------------- LOGIN PAGE ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if check_login(username, password):
            session["user"] = username
            return redirect("/home")
        else:
            return render_template("login.html", error="Wrong Username / Password")

    return render_template("login.html")


# ---------------- HOME PAGE ----------------
@app.route("/home", methods=["GET", "POST"])
def home():
    if "user" not in session:
        return redirect("/")

    result = ""
    chat = ""
    graph = ""

    if request.method == "POST":

        # ---------------- PREDICT BUTTON ----------------
        if "predict" in request.form:
            try:
                # Diabetes Inputs
                d = [
                    float(request.form["pregnancies"]),
                    float(request.form["glucose"]),
                    float(request.form["bp"]),
                    float(request.form["skin"]),
                    float(request.form["insulin"]),
                    float(request.form["bmi"]),
                    float(request.form["dpf"]),
                    float(request.form["age"])
                ]

                # Heart Inputs
                h = [
                    float(request.form["age"]),
                    float(request.form["sex"]),
                    float(request.form["cp"]),
                    float(request.form["trestbps"]),
                    float(request.form["chol"]),
                    float(request.form["fbs"]),
                    float(request.form["restecg"]),
                    float(request.form["thalach"]),
                    float(request.form["exang"]),
                    float(request.form["oldpeak"]),
                    float(request.form["slope"]),
                    float(request.form["ca"]),
                    float(request.form["thal"])
                ]

                # Prediction
                d_result = predict_diabetes(d)
                h_result = predict_heart(h)

                if d_result[0] == 1:
                    result += "⚠️ Diabetes Risk<br>"
                else:
                    result += "✅ Diabetes Normal<br>"

                if h_result[0] == 1:
                    result += "❤️ Heart Risk"
                else:
                    result += "💚 Heart Normal"

                # Graph
                if not os.path.exists("static"):
                    os.makedirs("static")

                plt.figure(figsize=(8, 4))
                plt.bar(
                    ["Glucose", "BP", "BMI", "Age"],
                    [d[1], d[2], d[5], d[7]]
                )
                plt.title("Health Report")
                plt.savefig("static/graph.png")
                plt.close()

                graph = "graph.png"

            except Exception as e:
                result = f"❌ Error: {e}"

        # ---------------- CHATBOT BUTTON ----------------
        if "chatbtn" in request.form:
            q = request.form["chat"].lower()

            if "hi" in q or "hello" in q:
                chat = "Hello 👋 Main AI Health Bot hoon."

            elif "name" in q:
                chat = "Mera naam AI Health Bot hai 🤖"

            elif "time" in q:
                chat = "Current time: " + datetime.now().strftime("%I:%M %p")

            elif "date" in q:
                chat = "Today's date: " + datetime.now().strftime("%d-%m-%Y")

            elif "diabetes" in q:
                chat = "Sugar kam lo, walk karo aur regular checkup karao 💪"

            elif "heart" in q:
                chat = "Exercise karo aur BP control rakho ❤️"

            elif "fever" in q:
                chat = "Rest karo aur pani piyo 🌡️"

            elif "headache" in q:
                chat = "Hydration rakho aur rest karo 😌"

            elif "diet" in q:
                chat = "Healthy diet lo: fruits, vegetables, protein 🍎"

            elif "exercise" in q:
                chat = "Roz 30 min walk best hai 🏃"

            elif "bye" in q:
                chat = "Bye 👋 Apna dhyan rakho."

            elif "thank" in q:
                chat = "Welcome 😊"

            else:
                chat = "Please consult doctor 👨‍⚕️"

    return render_template(
        "index.html",
        result=result,
        chat=chat,
        graph=graph
    )


# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)