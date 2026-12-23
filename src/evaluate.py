"""Afficher la matrice et les erreurs sur le jeu de test de démonstration."""
import joblib
from sklearn.metrics import classification_report, confusion_matrix

from train import LABELS, ROOT, partition_demo


def main() -> None:
    _, test = partition_demo()
    model = joblib.load(ROOT / "models" / "sentiment.joblib")
    labels = model.predict(test["review"])
    print(classification_report(test["label"], labels, labels=LABELS, zero_division=0))
    print(confusion_matrix(test["label"], labels, labels=LABELS))
    for (_, row), label in zip(test.iterrows(), labels, strict=True):
        if label != row["label"]:
            print(f"[{row['type']}] attendu={row['label']} prédit={label} — {row['review']}")


if __name__ == "__main__":
    main()
