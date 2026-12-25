
import pandas as pd
import re
import joblib
import os
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

# PROJECT DIRECTORIES
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
os.makedirs(STATIC_DIR, exist_ok=True)

# LOAD DATASET
data = pd.read_csv(os.path.join(BASE_DIR, "dataset.csv"))

# FEATURE EXTRACTION
def extract_features(text):
    text = str(text)
    url_count = len(
        re.findall(r'https?://|www\.', text.lower())
    )
    return text + (" suspiciousurl" * url_count)

data["text"] = data["text"].apply(extract_features)

X = data["text"]
y = data["label"]

# SPLIT DATASET
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# CREATE ML MODEL
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2)
    )),
    ("classifier", LogisticRegression(max_iter=1000))
])

# TRAIN MODEL
model.fit(X_train, y_train)

# PREDICTIONS
predictions = model.predict(X_test)

# ACCURACY
accuracy = accuracy_score(y_test, predictions)

print("\n===================================")
print(" PHISHING EMAIL DETECTION MODEL")
print("===================================")

print(f"\nModel Accuracy: {accuracy * 100:.2f}%")

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

# CONFUSION MATRIX
labels = ["phishing", "safe"]

cm = confusion_matrix(
    y_test,
    predictions,
    labels=labels
)

print("\nConfusion Matrix:")
print(cm)

# SAVE CONFUSION MATRIX GRAPH
plt.figure(figsize=(7, 5))

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Phishing", "Safe"],
    yticklabels=["Phishing", "Safe"]
)

plt.title("Phishing Email Detection - Confusion Matrix")
plt.xlabel("Predicted Label")
plt.ylabel("Actual Label")
plt.tight_layout()

graph_path = os.path.join(
    STATIC_DIR,
    "confusion_matrix.png"
)

plt.savefig(graph_path, dpi=300)
plt.close()

# SAVE TRAINED MODEL
model_path = os.path.join(
    BASE_DIR,
    "phishing_model.pkl"
)

joblib.dump(model, model_path)

print("\nConfusion matrix graph saved successfully!")
print("Location: static/confusion_matrix.png")
print("\nModel saved successfully!")
