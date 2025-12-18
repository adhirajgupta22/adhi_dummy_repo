from flask import Flask, request
app = Flask(__name__)

@app.route("/")
def home():
    return "OK"

@app.route("/login", methods=["GET", "POST"])
def login():
    return "login"

@app.route("/search")
def search():
    return request.args.get("q", "")

app.run(host="0.0.0.0", port=5000)
