import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request

from api.model import charger_modele, predire
from api.schemas import Avis, Resultat, Sante

logger = logging.getLogger(__name__)
NOM_MODELE = "tfidf-logreg"


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    app.state.modele = charger_modele()
    logger.info("Modèle chargé : %s", NOM_MODELE)
    try:
        yield
    finally:
        del app.state.modele


app = FastAPI(title="Sentiment App", lifespan=lifespan)


def verifier_modele(requete: Request) -> None:
    if getattr(requete.app.state, "modele", None) is None:
        raise HTTPException(status_code=503, detail="Modèle indisponible")


@app.get("/health")
def health(requete: Request) -> Sante:
    verifier_modele(requete)
    return Sante(status="OK", model=NOM_MODELE)


@app.post("/predict")
def prediction(avis: Avis, requete: Request) -> Resultat:
    verifier_modele(requete)
    try:
        return predire(avis.text)
    except ValueError as erreur:
        raise HTTPException(status_code=422, detail="texte vide") from erreur
    except Exception:
        logger.exception("Erreur de prédiction")
        raise HTTPException(status_code=500, detail="Erreur de prédiction") from None
