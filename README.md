# Happy Friday Messenger

A small Python automation that sends a random "Happy Friday" image to a list of friends and family on WhatsApp, once every Friday, through WhatsApp Web ([pywhatkit](https://github.com/Ankit404butfound/PyWhatKit)).

## Setup

```bash
pip install -r requirements.txt
cp contacts.example.txt contacts.txt   # add your numbers, one per line, e.g. +2126XXXXXXXX
python friday_whatsapp.py
```

- Put the images to choose from in `image/` (JPG or PNG).
- Change the caption with the `FRIDAY_CAPTION` environment variable.
- Keep WhatsApp Web logged in in your default browser.

## Privacy

Phone numbers are personal data. They live only in `contacts.txt`, which is git-ignored, together with pywhatkit's send log (`PyWhatKit_DB.txt`). The console only shows masked numbers.
