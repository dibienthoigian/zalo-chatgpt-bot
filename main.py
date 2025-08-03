import os
import openai
import requests
from flask import Flask, request, jsonify
from dotenv import load_dotenv

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")
ZALO_TOKEN = os.getenv("ZALO_OA_ACCESS_TOKEN")

app = Flask(__name__)

def send_zalo_message(user_id, message):
    url = "https://openapi.zalo.me/v2.0/oa/message"
    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "recipient": {"user_id": user_id},
        "message": {"text": message}
    }
    params = {"access_token": ZALO_TOKEN}
    requests.post(url, headers=headers, params=params, json=data)

@app.route("/zalo-webhook", methods=["POST"])
def webhook():
    data = request.json
    event = data.get("event_name")
    if event == "user_send_text":
        user_id = data["sender"]["id"]
        user_msg = data["message"]["text"]

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": user_msg}]
        )

        bot_reply = response['choices'][0]['message']['content']
        send_zalo_message(user_id, bot_reply)

    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
