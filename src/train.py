"""Entraîner et mesurer le pipeline TF-IDF et régression logistique."""
import argparse
import json
from pathlib import Path

import joblib
import pandas as pd
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]
ALLO = "https://huggingface.co/datasets/tblard/allocine/resolve/main/allocine/validation-00000-of-00001.parquet"
LABELS = ["negative", "positive"]


def partition_demo():
    data = pd.read_csv(ROOT / "data" / "demo_reviews.csv")
    return partition(data)


def partition(data):
    return train_test_split(data, test_size=0.2, random_state=42, stratify=data["label"])


def train(allocine: bool = False) -> dict:
    if allocine:
        local = ROOT / "data" / "allocine.parquet"
        data = pd.read_parquet(local if local.is_file() else ALLO)
        data["label"] = data["label"].map({0: "negative", 1: "positive"})
        training, test = partition(data[["review", "label"]].dropna())
    else:
        training, test = partition_demo()
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True)),
        ("clf", LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42)),
    ])
    model.fit(training["review"], training["label"])
    predictions = model.predict(test["review"])
    report = classification_report(test["label"], predictions, labels=LABELS, output_dict=True, zero_division=0)
    matrix = confusion_matrix(test["label"], predictions, labels=LABELS)
    metrics = {
        "source": "allocine" if allocine else "demo",
        "n_total": len(training) + len(test),
        "n_train": len(training),
        "n_test": len(test),
        "vocabulaire": len(model.named_steps["tfidf"].vocabulary_),
        "f1_macro": round(report["macro avg"]["f1-score"], 4),
        "rapport": report,
        "matrice_confusion": matrix.tolist(),
        "scikit_learn": sklearn.__version__,
    }
    stem = "_allocine" if allocine else ""
    joblib.dump(model, ROOT / "models" / f"sentiment{stem}.joblib")
    (ROOT / "models" / f"metrics{stem}.json").write_text(
        json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Source : {metrics['source']}, {metrics['n_total']} avis")
    print(f"Vocabulaire : {metrics['vocabulaire']} termes, F1 macro : {metrics['f1_macro']:.3f}")
    print(matrix)
    return metrics


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--allocine", action="store_true", help="Entraîner un second modèle sur Allociné.")
    train(parser.parse_args().allocine)
