from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    #return("App is running")
    return "App is running (" + app_env + ")"

@app.route("/health")
def health():
    return("ok")

app_env = os.environ.get("APP_ENV", "dev")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)