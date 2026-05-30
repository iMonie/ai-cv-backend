from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

SELAR_API_KEY = os.environ.get("SELAR_API_KEY")

@app.route("/")
def home():
    return "✅ Backend is running"

@app.route("/verify")
def verify():

    ref = request.args.get("ref")

    if not ref:
        return jsonify({"status": "error", "message": "No reference"}), 400

    url = f"https://api.selar.co/v2/payments/verify/{ref}"

    headers = {
        "Authorization": f"Bearer {SELAR_API_KEY}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()

        if data.get("status") == "success":

            amount = data["data"]["amount"]

            if amount >= 3000:
                plan = "premium"
            else:
                plan = "basic"

            return jsonify({
                "status": "success",
                "plan": plan
            })

    return jsonify({"status": "failed"}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)