import requests
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("ACCESS_TOKEN")

def Log(stack, level, package, message):
    if not TOKEN:
        print("ERROR: Missing token")
        return

    payload = {
        "stack": str(stack),
        "level": str(level),
        "package": str(package),
        "message": str(message)
    }

    try:
        response = requests.post(
            "http://20.207.122.201/evaluation-service/logs",
            json=payload,
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Content-Type": "application/json"
            }
        )

        print("Log response:", response.status_code, response.text)

    except Exception as e:
        print("Logging failed:", e)