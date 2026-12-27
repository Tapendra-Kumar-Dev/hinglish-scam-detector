# Hinglish Scam Detector

A small project for checking suspicious SMS and WhatsApp messages in English or Hinglish. Paste a message and press **Check** to get a scam score and see which warning signs matched.

[Open the live app](https://hinglish-scam-detector.streamlit.app/)

This is a basic demo. It can miss a scam or flag a normal message, so use your judgement too.

## Run locally

You’ll need Python 3.10 or newer. The first run downloads an English SMS dataset, so it needs an internet connection.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

## About the data

The model uses word and character patterns from English SMS examples and a small Hinglish set. The warning signs below a result are simple text matches; they aren’t an explanation of the model’s score.

The Hinglish messages were made as examples for this project. They aren’t real conversations: there are 32 training messages and 16 test messages. The training set is repeated to give it more weight. That’s nowhere near enough data to say how well this works on real messages, so treat the test scores as a basic check of the project, not proof that the detector is accurate.

The English SMS data is from [justmarkham/pycon-2016-tutorial](https://github.com/justmarkham/pycon-2016-tutorial).

Please don’t paste messages with names, phone numbers, or account details into the app. Never share an OTP, PIN, or card details with someone who contacts you.

## License

There’s no license in this repository yet.
