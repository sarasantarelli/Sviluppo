"""Regole che decidono chi si può contattare, quando, e quanti messaggi al giorno."""

import re
from datetime import date, timedelta

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _data(testo):
    return date.fromisoformat(testo) if testo else None


def motivo_blocco(contatto, optout):
    """Restituisce il motivo per cui NON si può scrivere, oppure None."""
    email = contatto["email"].strip().lower()
    if not EMAIL.match(email):
        return "email non valida"
    if email in optout or email.split("@")[1] in optout:
        return "in lista opt-out"
    if not contatto["fonte"].strip():
        return "manca la fonte dell'indirizzo"
    if contatto["segmento"].strip().lower() == "privato":
        return "persona fisica non professionista"
    if contatto["stato"] == "optout":
        return "ha chiesto di non essere ricontattato"
    return None


def primo_contatto_possibile(contatto, optout):
    return contatto["stato"] == "da_contattare" and motivo_blocco(contatto, optout) is None


def sollecito_dovuto(contatto, oggi, giorni, max_solleciti, optout):
    if contatto["stato"] != "inviata" or motivo_blocco(contatto, optout):
        return False
    ultimo = _data(contatto["ultimo_contatto"])
    if ultimo is None or contatto["solleciti"] >= max_solleciti:
        return False
    return oggi >= ultimo + timedelta(days=giorni)


def da_chiudere_senza_risposta(contatto, oggi, giorni, max_solleciti):
    """Ha già ricevuto tutti i solleciti previsti e il tempo di attesa è passato."""
    if contatto["stato"] != "inviata":
        return False
    ultimo = _data(contatto["ultimo_contatto"])
    if ultimo is None or contatto["solleciti"] < max_solleciti:
        return False
    return oggi >= ultimo + timedelta(days=giorni)


def posti_rimasti(eventi, oggi, limite):
    """Quanti messaggi si possono ancora preparare oggi."""
    usati = sum(
        1
        for e in eventi
        if e["data"] == oggi.isoformat() and e["evento"] in ("inviata", "sollecito")
    )
    return max(0, limite - usati)
