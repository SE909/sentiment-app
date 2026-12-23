import pandas as pd
import streamlit as st

from ui import client


def afficher_avis(session) -> None:
    texte = st.text_area("Avis client")
    if st.button("Analyser"):
        reponse = client.predire(session, texte)
        if reponse.ok and reponse.label is not None and reponse.score is not None:
            st.metric(client.VERDICTS[reponse.label], f"{reponse.score:.0%}")
            if reponse.label == "INDETERMINE":
                st.info("Confiance sous le seuil d’abstention. Faites relire cet avis.")
        elif reponse.message == client.REFUS:
            st.warning(reponse.message)
        else:
            st.error(reponse.message)


def afficher_lot(session) -> None:
    fichier = st.file_uploader("Fichier CSV avec une colonne text", type=["csv"])
    if fichier is None:
        st.session_state.pop("resultats", None)
        st.session_state.pop("source_csv", None)
        return
    source = (fichier.name, fichier.size, fichier.file_id)
    if st.session_state.get("source_csv") != source:
        st.session_state.pop("resultats", None)
        st.session_state.source_csv = source
    try:
        cadre = pd.read_csv(fichier, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    except (ValueError, UnicodeError):
        st.error("CSV illisible. Enregistrez-le en UTF-8 avec des virgules.")
        return
    if "text" not in cadre or cadre.empty:
        st.error("Le CSV doit contenir une colonne text et au moins un avis.")
        return
    if st.button("Analyser le fichier"):
        with st.spinner("Analyse des avis…"):
            st.session_state.resultats = client.predire_lot(session, cadre["text"].tolist())
    if "resultats" in st.session_state:
        lignes = st.session_state.resultats
        st.dataframe(pd.DataFrame(lignes), hide_index=True)
        resultat = client.resumer(lignes)
        st.write(
            f"Positifs {resultat['POSITIVE']} · Négatifs {resultat['NEGATIVE']} · "
            f"À vérifier {resultat['INDETERMINE']} · Erreurs {resultat['ERREUR']}"
        )
        export = pd.DataFrame(lignes).to_csv(index=False).encode("utf-8-sig")
        st.download_button("Télécharger les résultats", export, "resultats.csv", "text/csv")


def main() -> None:
    st.set_page_config(page_title="Analyse de sentiment")
    st.title("Analyse de sentiment des avis")
    with client.creer_session() as session:
        etat = client.sante(session)
        if etat.ok:
            st.caption(f"API prête : {etat.message}")
        else:
            st.error(etat.message)
        avis, lot = st.tabs(["Un avis", "Un fichier d’avis"])
        with avis:
            afficher_avis(session)
        with lot:
            afficher_lot(session)


if __name__ == "__main__":
    main()
