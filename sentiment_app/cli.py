"""Commande sentiment."""
import argparse
import importlib.util
import sys
from pathlib import Path
from subprocess import call

import uvicorn

from api.model import predire
from sentiment_app import __version__


def main() -> int:
    parser = argparse.ArgumentParser(prog="sentiment")
    parser.add_argument("--version", action="version", version=f"sentiment-app {__version__}")
    commandes = parser.add_subparsers(dest="commande", required=True)
    prediction = commandes.add_parser("predict", help="Analyser un avis")
    prediction.add_argument("text")
    serve = commandes.add_parser("serve", help="Démarrer l’API")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8000)
    ui = commandes.add_parser("ui", help="Démarrer Streamlit")
    ui.add_argument("--port", type=int, default=8501)
    args = parser.parse_args()

    if args.commande == "predict":
        try:
            print(predire(args.text).model_dump_json())
        except (FileNotFoundError, ValueError) as erreur:
            print(erreur, file=sys.stderr)
            return 1
    elif args.commande == "serve":
        uvicorn.run("api.main:app", host=args.host, port=args.port)
    else:
        if importlib.util.find_spec("streamlit") is None:
            parser.exit(1, "Installez l’interface avec pip install sentiment-app[ui].\n")
        app = Path(__file__).resolve().parents[1] / "ui" / "app.py"
        return call([sys.executable, "-m", "streamlit", "run", str(app), "--server.port", str(args.port)])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
