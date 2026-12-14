"""Happy Friday Auto-Sender.

Sends a random image with a "Happy Friday" caption to every number in
contacts.txt, once each Friday, through WhatsApp Web (pywhatkit).

Phone numbers are private data, so they are read from contacts.txt, which is
git-ignored, and never kept in the code.
"""

import os
import random
import re
import sys
import time
from datetime import datetime

import pywhatkit

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTACTS_FILE = os.environ.get("CONTACTS_FILE", os.path.join(BASE_DIR, "contacts.txt"))
IMAGE_FOLDER = os.path.join(BASE_DIR, "image")
IMAGE_EXTENSIONS = (".jpg", ".jpeg", ".png")
CAPTION = os.environ.get("FRIDAY_CAPTION", "Happy Friday 😊")

# International format: +, country code, 8 to 15 digits in total.
PHONE_RE = re.compile(r"^\+[1-9]\d{7,14}$")


def mask(number: str) -> str:
    """Hide most of a number before printing it to the console or logs."""
    return number[:4] + "*" * (len(number) - 6) + number[-2:]


def load_contacts(path: str = CONTACTS_FILE) -> list[str]:
    if not os.path.exists(path):
        sys.exit(f"Missing {path}. Copy contacts.example.txt to contacts.txt and add your numbers.")

    numbers = []
    with open(path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            number = line.strip().replace(" ", "")
            if not number or number.startswith("#"):
                continue
            if not PHONE_RE.match(number):
                print(f"Skipping invalid number on line {line_no}")
                continue
            numbers.append(number)

    if not numbers:
        sys.exit("No valid numbers in contacts.txt.")
    return list(dict.fromkeys(numbers))  # drop duplicates, keep order


def get_random_image() -> str:
    images = [
        os.path.join(IMAGE_FOLDER, name)
        for name in sorted(os.listdir(IMAGE_FOLDER))
        if name.lower().endswith(IMAGE_EXTENSIONS)
    ]
    if not images:
        sys.exit(f"No images found in {IMAGE_FOLDER}.")
    return random.choice(images)


def send_to_all(numbers: list[str]) -> None:
    image = get_random_image()
    print(f"\n🎲 Selected image: {os.path.basename(image)}\n")

    for number in numbers:
        print(f"➡️ Sending to {mask(number)} ...")
        try:
            pywhatkit.sendwhats_image(
                receiver=number,
                img_path=image,
                caption=CAPTION,
                wait_time=20,
                tab_close=True,
            )
        except Exception as exc:  # keep going if one number fails
            print(f"⚠️ Failed for {mask(number)}: {exc}")
        time.sleep(10)

    print("\n🎉 Done.\n")


def main() -> None:
    numbers = load_contacts()
    print(f"⏳ Waiting for Friday... ({len(numbers)} contacts loaded)")

    last_sent_week = None  # prevents sending twice on the same Friday

    while True:
        now = datetime.now()
        if now.weekday() == 4:  # Friday
            week = now.isocalendar().week
            if week != last_sent_week:
                print("\n📅 Today is Friday — sending now!")
                send_to_all(numbers)
                last_sent_week = week
        time.sleep(60)


if __name__ == "__main__":
    main()
