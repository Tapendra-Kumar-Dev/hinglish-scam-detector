"""Trains a scam detector on English SMS plus a small Hinglish set."""
import re
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline, make_union

URL = "https://raw.githubusercontent.com/justmarkham/pycon-2016-tutorial/master/data/sms.tsv"
DATA_DIR = Path(__file__).resolve().parent / "data"

RED_FLAGS = {
    "Asks for OTP, PIN or card details": r"\b(otp|pin|cvv|card number)\b",
    "Creates urgency": r"\b(urgent|turant|abhi|aaj|immediately|now)\b",
    "Promises money or a prize": r"\b(lottery|jeeta|jeeti|inaam|prize|won|cashback|reward)\b",
    "Threatens to block or cut": r"\b(band|block|kat|freeze|suspend\w*)\b",
    "Contains a link or phone number": r"(https?://|www\.|\b\d{10,}\b)",
}


def red_flags(text):
    return [name for name, pattern in RED_FLAGS.items() if re.search(pattern, text.lower())]


def build_model():
    # Character n-grams cope with varied Hinglish spellings (jeeta, jeeti, jita)
    features = make_union(
        TfidfVectorizer(ngram_range=(1, 2)),
        TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=2))
    return make_pipeline(features, LogisticRegression(alpha=0.1, class_weight="balanced", max_iter=2000))


def evaluate(model, x, y):
    predicted = model.predict(x)
    return {"accuracy": accuracy_score(y, predicted),
            "precision": precision_score(y, predicted),
            "recall": recall_score(y, predicted)}


def train():
    english = pd.read_csv(URL, sep="\t", names=["label", "message"])
    english_train, english_test = train_test_split(
        english, test_size=0.2, random_state=42, stratify=english["label"])
    hinglish_train = pd.read_csv(DATA_DIR / "hinglish_train.csv")
    hinglish_test = pd.read_csv(DATA_DIR / "hinglish_test.csv")

    scores = {}
    for name, frame in [("English only", english_train),
                        ("English + Hinglish", pd.concat([english_train] + [hinglish_train] * 10))]:
        model = build_model().fit(frame["message"], frame["label"] == "spam")
        for language, test in [("English", english_test), ("Hinglish", hinglish_test)]:
            scores[f"{name} (tested on {language})"] = evaluate(
                model, test["message"], test["label"] == "spam")
    return model, scores


if __name__ == "__main__":
    for name, result in train()[1].items():
        print(name, {key: round(float(value), 3) for key, value in result.items()})
