from flask import Flask, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager

import subprocess
import requests
import time

from swagger.api import api

from routes.chat_routes import chat_ns
from routes.auth_routes import auth_ns


app = Flask(__name__)

@app.before_request
def normalize_auth_header():
    auth = request.headers.get("Authorization")
    if auth and not auth.startswith("Bearer "):
        token = auth.split(" ")[-1]
        request.environ["HTTP_AUTHORIZATION"] = f"Bearer {token}"


app.config["JWT_SECRET_KEY"] = "8f5d3b9c1a2e7f6d4c8b0a9e5f1d3c7b6a2e9f4c8d1b7a5e3f6c9d0a2b4e8f1"
app.config["JWT_TOKEN_LOCATION"] = ["headers"]
app.config["JWT_HEADER_NAME"] = "Authorization"
app.config["JWT_HEADER_TYPE"] = "Bearer"
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = False
# app.config["JWT_COOKIE_HTTPONLY"] = True
# app.config["JWT_COOKIE_CSRF_PROTECT"] = False
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = False

jwt = JWTManager(app)
# CORS
CORS(
    app,
    supports_credentials=True
)

# Swagger
api.init_app(app)

# Namespaces
api.add_namespace(auth_ns)
api.add_namespace(chat_ns)


def start_ollama():
    try:
        requests.get(
            "http://localhost:11434",
            timeout=2
        )
        print("Ollama already running")
        return

    except Exception:
        pass

    try:
        print("Starting Ollama...")

        subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        time.sleep(5)

        print("Ollama started")

    except Exception as e:
        print(
            "Failed to start Ollama:",
            str(e)
        )


if __name__ == "__main__":

    start_ollama()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )