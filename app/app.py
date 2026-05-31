from flask import Flask
import os

app = Flask(__name__)

APP_NAME = os.getenv("APP_NAME", "DevOps CI/CD Web App")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

@app.route("/")
def home():
    return {
        "message": "Hello Aditya! Your DevOps app is running successfully.",
        "app_name": APP_NAME,
        "version": APP_VERSION,
        "status": "healthy"
    }

@app.route("/health")
def health():
    return {
        "status": "UP"
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)