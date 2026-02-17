from flask import Flask, request, redirect, make_response, render_template
import jwt
import datetime
import os

app = Flask(__name__)

SECRET_KEY = "supersecretkey"
FLAG = os.environ.get("FLAG", "CTF{test_flag}")

@app.route("/")
def home():
    return redirect("/login")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]

        payload = {
            "username": username,
            "role": "user",
            "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=30)
        }

        token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

        resp = make_response(redirect("/dashboard"))
        resp.set_cookie("token", token)
        return resp

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    token = request.cookies.get("token")

    if not token:
        return redirect("/login")

    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])

        if decoded["role"] == "admin":
            return f"<h2>Welcome Admin</h2><p>Flag: {FLAG}</p>"
        else:
            return f"<h2>Welcome {decoded['username']}</h2><p>You are not admin.</p>"

    except:
        return "Invalid token!"

if __name__ == "__main__":
    app.run(debug=True)
