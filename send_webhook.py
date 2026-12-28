import os
import sys
import requests

# Webhook URL environment variable se lega, warna placeholder use karega
WEBHOOK_URL = os.getenv("WEBHOOK_URL") or "https://sparkflow.laptop8248.workers.dev/api/webhook/5702f5175b6ead58ddf7f9475e6c9d07"

payload = {
    "image_url": "https://i.pinimg.com/originals/13/0b/3e/130b3e563e448e2fe200270944eb2144.jpg",
    "title": "Test Automation Post",
    "description": "Yeh ek sample description hai public webhook JSON format test karne ke liye.",
    "hashtags": "#testing #automation #webhook #demo",
}

def send_test_webhook():
    if "YOUR_PUBLIC_WEBHOOK_URL_HERE" in WEBHOOK_URL:
        print("Error: Pehle apna actual WEBHOOK_URL set karein.")
        sys.exit(1)

    try:
        response = requests.post(
            WEBHOOK_URL,
            json=payload,
            headers={"Content-Type": "application/json"},
            timeout=15,
        )
        response.raise_for_status()
        print(f"Success! Status Code: {response.status_code}")
        print(f"Response: {response.text}")
    except requests.exceptions.RequestException as err:
        print(f"Webhook send karne mein error: {err}")
        sys.exit(1)

if __name__ == "__main__":
    send_test_webhook()
