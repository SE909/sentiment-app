from typing import Literal

from pydantic import BaseModel, Field, StrictStr, field_validator

Verdict = Literal["POSITIVE", "NEGATIVE", "INDETERMINE"]


class Avis(BaseModel):
    text: StrictStr = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def texte_non_blanc(cls, texte: str) -> str:
        if not texte.strip():
            raise ValueError("texte vide")
        return texte


class Resultat(BaseModel):
    label: Verdict
    score: float = Field(ge=0.0, le=1.0)
    text: str


class Sante(BaseModel):
    status: Literal["OK"]
    model: str
