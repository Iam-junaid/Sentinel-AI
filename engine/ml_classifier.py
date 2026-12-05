
import pandas as pd
import joblib

from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report


# --------------------------------------------------
# FILE PATHS
# --------------------------------------------------

ENGINE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = ENGINE_DIR.parent

MODEL_PATH = ENGINE_DIR / "scam_model.joblib"

# Cached model instance
_model = None


# --------------------------------------------------
# TRAIN ML MODEL
# --------------------------------------------------

def train_model(dataset_path="data/sample_messages.csv"):

    global _model

    dataset_path = Path(dataset_path)

    if not dataset_path.is_absolute():
        dataset_path = PROJECT_DIR / dataset_path

    if not dataset_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {dataset_path}"
        )

    data = pd.read_csv(dataset_path)

    required_columns = {"message", "label"}

    if not required_columns.issubset(data.columns):
        raise ValueError(
            "Dataset must contain 'message' and 'label' columns."
        )

    data = data.dropna(subset=["message", "label"])

    X = data["message"].astype(str)
    y = data["label"].astype(str).str.strip().str.lower()

    if y.nunique() < 2:
        raise ValueError(
            "Dataset must contain both classes."
        )

    if y.value_counts().min() < 2:
        raise ValueError(
            "Each class must contain at least two samples."
        )

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    model = Pipeline([
        ("tfidf", TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2)
        )),

        ("classifier", LogisticRegression(
            max_iter=1000,
            class_weight="balanced"
        ))
    ])

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("\nMODEL EVALUATION:")
    print(classification_report(y_test, predictions))

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    joblib.dump(model, MODEL_PATH)

    # Update cached model
    _model = model

    print("\nModel saved successfully!")
    print(f"Model location: {MODEL_PATH}")

    return model


# --------------------------------------------------
# LOAD TRAINED MODEL
# --------------------------------------------------

def load_model():

    global _model

    if _model is None:

        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                "Trained model not found. "
                "Please train the model first."
            )

        _model = joblib.load(MODEL_PATH)

        print("ML model loaded successfully!")

    return _model


# --------------------------------------------------
# PREDICT MESSAGE
# --------------------------------------------------

def predict_message(message):

    if not isinstance(message, str) or not message.strip():
        raise ValueError(
            "Please enter a valid message."
        )

    model = load_model()

    prediction = model.predict([message])[0]

    probabilities = model.predict_proba([message])[0]

    confidence = float(max(probabilities))

    return {
        "prediction": str(prediction),
        "confidence": round(confidence * 100, 2)
    }
