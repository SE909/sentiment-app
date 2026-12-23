"""Comparer couverture, exactitude et erreurs sur le test de démonstration."""
import joblib

from train import ROOT, partition_demo


def main() -> None:
    _, test = partition_demo()
    model = joblib.load(ROOT / "models" / "sentiment.joblib")
    scores = model.predict_proba(test["review"])
    print("seuil  réponses  couverture  exactitude  erreurs  abstentions")
    for seuil in (0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.90):
        predictions = [
            (model.classes_[int(score.argmax())], attendu)
            for score, attendu in zip(scores, test["label"], strict=True)
            if score.max() >= seuil
        ]
        erreurs = sum(predit != attendu for predit, attendu in predictions)
        n = len(predictions)
        exactitude = f"{(n-erreurs)/n:.3f}" if n else "n/a"
        print(f"{seuil:.2f}   {n:>8}  {n/len(test):>10.1%}  {exactitude:>10}  {erreurs:>7}  {len(test)-n:>11}")


if __name__ == "__main__":
    main()
