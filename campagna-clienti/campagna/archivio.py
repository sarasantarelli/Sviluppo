"""Lettura e scrittura dei file CSV. Nessuna dipendenza esterna."""

import csv
import os
from datetime import date

from .modelli import CAMPI


def leggi_contatti(percorso):
    with open(percorso, newline="", encoding="utf-8") as f:
        righe = list(csv.DictReader(f))
    for r in righe:
        for campo in CAMPI:
            r.setdefault(campo, "")
            if r[campo] is None:
                r[campo] = ""
        r["solleciti"] = int(r["solleciti"] or 0)
        r["stato"] = r["stato"] or "da_contattare"
    return righe


def scrivi_contatti(percorso, righe):
    with open(percorso, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CAMPI, extrasaction="ignore")
        w.writeheader()
        for r in righe:
            w.writerow(r)


def registra_evento(percorso, id_contatto, evento, oggi=None):
    nuovo = not os.path.exists(percorso)
    with open(percorso, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if nuovo:
            w.writerow(["data", "id", "evento"])
        w.writerow([(oggi or date.today()).isoformat(), id_contatto, evento])


def leggi_eventi(percorso):
    if not os.path.exists(percorso):
        return []
    with open(percorso, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def leggi_optout(percorso):
    """Un indirizzo o un dominio per riga, in minuscolo."""
    if not os.path.exists(percorso):
        return set()
    with open(percorso, encoding="utf-8") as f:
        return {riga.strip().lower() for riga in f if riga.strip() and not riga.startswith("#")}


def aggiungi_optout(percorso, email):
    with open(percorso, "a", encoding="utf-8") as f:
        f.write(email.strip().lower() + "\n")
