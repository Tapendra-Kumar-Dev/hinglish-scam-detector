# Hinglish Scam Detector

I made this small app to help spot suspicious SMS and WhatsApp messages in English or Hinglish. Paste a message and it gives you a rough scam score, along with a few warning signs it noticed.

[Try the live app](https://hinglish-scam-detector.streamlit.app/)

It’s only a quick second opinion. A high score doesn’t prove a message is a scam, and a low score doesn’t make it safe.

## Run it locally

You’ll need Python 3.10 or newer. The first run needs an internet connection to download the English SMS dataset.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

## How it works

The model learns from English SMS examples and a small set of Hinglish examples. It looks at word and character patterns, so it can pick up some spelling variations. The warning signs shown under a result come from simple text checks; they’re there to give a bit of context, not to explain every decision the model makes.

The Hinglish examples were made for this project, not collected from real conversations. There are 32 training examples and 16 test examples, and the training examples are repeated to give them more weight. That’s far too little data to judge how well the detector would work on messages people actually receive. The test scores are useful for checking that the code runs, but they are not a measure of real-world accuracy.

The English SMS data comes from [justmarkham/pycon-2016-tutorial](https://github.com/justmarkham/pycon-2016-tutorial).

## Please keep private details out

Don’t paste messages that include someone’s name, phone number, account details, or other private information. Never share an OTP, PIN, or card details with someone who contacts you.

## License

This repository doesn’t have a license yet, so reuse isn’t granted by default.
