"""Composizione dei messaggi a partire dai template e dai segmenti."""

import json
import os
from string import Template


def carica_json(percorso):
    with open(percorso, encoding="utf-8") as f:
        return json.load(f)


def carica_template(cartella, nome):
    """Il file ha una riga 'Oggetto: ...', una riga vuota, poi il corpo."""
    with open(os.path.join(cartella, nome), encoding="utf-8") as f:
        testo = f.read()
    riga_oggetto, _, corpo = testo.partition("\n\n")
    return riga_oggetto.replace("Oggetto:", "", 1).strip(), corpo.strip()


def componi(contatto, config, segmenti, cartella_template, tipo="primo"):
    """Restituisce (oggetto, corpo). tipo: 'primo' oppure 'sollecito'."""
    segmento = segmenti.get(contatto["segmento"]) or segmenti["default"]
    nome_file = "primo_contatto.txt" if tipo == "primo" else "sollecito.txt"
    oggetto_tpl, corpo_tpl = carica_template(cartella_template, nome_file)
    m = config["mittente"]
    valori = {
        "oggetto_segmento": segmento["oggetto"],
        "gancio": segmento["gancio"],
        "comune": contatto["comune"],
        "nome_mittente": m["nome"],
        "azienda": m["azienda"],
        "citta": m["citta"],
        "telefono": m["telefono"],
    }
    oggetto = Template(oggetto_tpl).safe_substitute(valori)
    corpo = Template(corpo_tpl).safe_substitute(valori)
    return oggetto, corpo
