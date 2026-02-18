import os
import json
from fastapi import FastAPI

app = FastAPI()

APP_ENV = os.getenv("APP_ENV", "dev")
APP_MESSAGE = os.getenv("APP_MESSAGE", "Test")
APP_USERNAME = os.getenv("APP_USERNAME", "admin")
APP_PASSWORD = os.getenv("APP_PASSWORD", "admin")

CONFIG_PATH = "/app/config/config.json"


def load_config():
    try:
        with open(CONFIG_PATH, "r") as f:
            return json.load(f)
    except Exception as e:
        return {"error": str(e)}


@app.get("/")
def root():
    return {"message": APP_MESSAGE, "environment": APP_ENV}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/config")
def get_config():
    return load_config()


@app.get("/secret")
def check_secret():
    return {"username": APP_USERNAME, "password_defined": APP_PASSWORD != "admin"}
