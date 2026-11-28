
import os
import requests
from dotenv import load_dotenv

load_dotenv()


def split_message(message, max_length=3800):
    chunks = []
    current = ""

    for line in message.splitlines(keepends=True):
        if len(current) + len(line) > max_length:
            if current:
                chunks.append(current)
                current = ""

            # Handle an unusually long individual line.
            while len(line) > max_length:
                chunks.append(line[:max_length])
                line = line[max_length:]

        current += line

    if current:
        chunks.append(current)

    return chunks


def send_telegram_message(message):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    if not token or not chat_id:
        print("Telegram credentials not configured.")
        return False

    url = f"https://api.telegram.org/bot{token}/sendMessage"

    try:
        chunks = split_message(message)

        for chunk in chunks:
            response = requests.post(
                url,
                data={
                    "chat_id": chat_id,
                    "text": chunk,
                    "disable_web_page_preview": True,
                },
                timeout=20,
            )

            response.raise_for_status()

            if not response.json().get("ok"):
                print("Telegram rejected a message.")
                return False

        print("Telegram notification sent successfully!")
        return True

    except requests.RequestException as error:
        print(f"Telegram notification failed: {error}")
        return False
