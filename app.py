from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from Render + Flask!"

if __name__ == "__main__":
    # Run locally with Flask’s dev server
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
