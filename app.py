from flask import Flask, request, jsonify
import socket, os

app = Flask(__name__)

@app.get("/")
def home():
    return "Welcome to my Dockerized Python Web App!"

@app.get("/info")
def info():
    return jsonify(
        container=socket.gethostname(),
        python=os.popen("python --version").read().strip(),
        status="running inside Docker"
    )

@app.get("/health")
def health():
    return "ok", 200

@app.get("/calc/add")
def add():
    try:
        a = float(request.args.get("a", 0))
        b = float(request.args.get("b", 0))
        return jsonify(operation="add", a=a, b=b, result=a+b)
    except ValueError:
        return jsonify(error="Invalid input"), 400

@app.get("/calc/multiply")
def multiply():
    try:
        a = float(request.args.get("a", 1))
        b = float(request.args.get("b", 1))
        return jsonify(operation="multiply", a=a, b=b, result=a*b)
    except ValueError:
        return jsonify(error="Invalid input"), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
