# Hinglish Scam Detector

A Streamlit app that scores a pasted SMS or WhatsApp message for scam signals in English and Hinglish, then lists simple warning signs.

## Run locally

Requires Python 3.10 or newer and an internet connection on first startup. The English SMS dataset is downloaded from the URL in `model.py` when the model trains.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

## Deploy

The app is ready for Streamlit Community Cloud. Push this repository to GitHub, choose **Create app** in Streamlit Community Cloud, select the repository's `main` branch and `app.py`, then deploy. No secrets or environment variables are required. The first launch needs internet access to download the English dataset.

## Method and limitations

- Word and character TF-IDF features; character n-grams handle spelling variants.
- Class-balanced Logistic Regression.
- Regex warning signs appear alongside the score; they do not explain the model itself.
- The English SMS collection is read from `justmarkham/pycon-2016-tutorial` on GitHub.
- The Hinglish set contains 32 AI-written training messages and 16 AI-written test messages. Training repeats the 32 Hinglish examples 10 times.

The reported Hinglish test recall is **not evidence of real-world accuracy**. The test set is small, synthetic, and stylistically close to the training set. Evaluation on real, appropriately consented messages is still needed. Never paste messages with personal, financial, or account details into the app, and never share an OTP or PIN.

## License

No license is provided. Add a license before inviting reuse or contributions.
