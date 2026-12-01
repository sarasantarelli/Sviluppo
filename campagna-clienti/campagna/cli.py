"""Comandi: prepara, segna, report. Non invia nessuna mail: prepara le bozze da rivedere."""

import argparse
import os
import sys
from datetime import date

from . import archivio, messaggi, regole
from .modelli import EVENTI

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _percorsi(config):
    dati = os.path.join(RADICE, config.get("cartella_dati", "dati"))
    return {
        "contatti": os.path.join(dati, "contatti.csv"),
        "eventi": os.path.join(dati, "eventi.csv"),
        "optout": os.path.join(dati, "optout.txt"),
        "uscita": os.path.join(RADICE, "uscita"),
        "template": os.path.join(RADICE, "templates"),
        "segmenti": os.path.join(RADICE, "config", "segmenti.json"),
    }


def _config():
    privata = os.path.join(RADICE, "config", "campagna.json")
    esempio = os.path.join(RADICE, "config", "campagna.example.json")
    return messaggi.carica_json(privata if os.path.exists(privata) else esempio)


def _scrivi_bozza(cartella, contatto, oggetto, corpo, tipo):
    os.makedirs(cartella, exist_ok=True)
    nome = "{}-{}.txt".format(contatto["id"], tipo)
    with open(os.path.join(cartella, nome), "w", encoding="utf-8") as f:
        f.write("A: {}\nOggetto: {}\n\n{}\n".format(contatto["email"], oggetto, corpo))
    return nome


def prepara(args):
    config = _config()
    p = _percorsi(config)
    oggi = date.today()
    contatti = archivio.leggi_contatti(p["contatti"])
    optout = archivio.leggi_optout(p["optout"])
    eventi = archivio.leggi_eventi(p["eventi"])
    segmenti = messaggi.carica_json(p["segmenti"])
    posti = regole.posti_rimasti(eventi, oggi, config["limite_giornaliero"])
    cartella = os.path.join(p["uscita"], oggi.isoformat())

    scritte, saltati = [], []
    for c in contatti:
        if posti <= 0:
            break
        tipo = None
        if regole.sollecito_dovuto(c, oggi, config["giorni_sollecito"], config["max_solleciti"], optout):
            tipo = "sollecito"
        elif regole.primo_contatto_possibile(c, optout):
            tipo = "primo"
        elif c["stato"] == "da_contattare":
            saltati.append((c["id"], regole.motivo_blocco(c, optout)))
        if tipo:
            oggetto, corpo = messaggi.componi(c, config, segmenti, p["template"], tipo)
            scritte.append(_scrivi_bozza(cartella, c, oggetto, corpo, tipo))
            posti -= 1

    print("Bozze preparate: {} (cartella {})".format(len(scritte), cartella))
    for nome in scritte:
        print("  -", nome)
    if saltati:
        print("Non preparati:")
        for id_contatto, motivo in saltati:
            print("  - {}: {}".format(id_contatto, motivo))
    if scritte:
        print("Dopo l'invio: python -m campagna segna <id> inviata  (o sollecito)")


def segna(args):
    config = _config()
    p = _percorsi(config)
    if args.evento not in EVENTI:
        sys.exit("Evento non valido. Scegli tra: " + ", ".join(EVENTI))
    contatti = archivio.leggi_contatti(p["contatti"])
    trovato = [c for c in contatti if c["id"] == args.id]
    if not trovato:
        sys.exit("Contatto non trovato: " + args.id)
    c = trovato[0]
    oggi = date.today()
    c["stato"] = EVENTI[args.evento]
    if args.evento in ("inviata", "sollecito"):
        c["ultimo_contatto"] = oggi.isoformat()
    if args.evento == "sollecito":
        c["solleciti"] += 1
    if args.evento == "optout":
        archivio.aggiungi_optout(p["optout"], c["email"])
    archivio.scrivi_contatti(p["contatti"], contatti)
    archivio.registra_evento(p["eventi"], c["id"], args.evento, oggi)
    print("{}: {} -> stato {}".format(c["id"], args.evento, c["stato"]))


def report(args):
    config = _config()
    p = _percorsi(config)
    oggi = date.today()
    contatti = archivio.leggi_contatti(p["contatti"])
    optout = archivio.leggi_optout(p["optout"])
    eventi = archivio.leggi_eventi(p["eventi"])

    conteggi = {}
    for c in contatti:
        conteggi[c["stato"]] = conteggi.get(c["stato"], 0) + 1
    print("Contatti: {}".format(len(contatti)))
    for stato, n in sorted(conteggi.items()):
        print("  {:<18} {}".format(stato, n))

    risposte = [c for c in contatti if c["stato"] == "risposta"]
    print("\nDA GESTIRE TU (hanno risposto): {}".format(len(risposte)))
    for c in risposte:
        print("  - {} ({}) {} {}".format(c["nome"], c["comune"], c["telefono"], c["email"]))

    solleciti = [
        c for c in contatti
        if regole.sollecito_dovuto(c, oggi, config["giorni_sollecito"], config["max_solleciti"], optout)
    ]
    print("\nSolleciti dovuti oggi: {}".format(len(solleciti)))
    for c in solleciti:
        print("  - {} (ultimo contatto {})".format(c["nome"], c["ultimo_contatto"]))

    chiudere = [
        c for c in contatti
        if regole.da_chiudere_senza_risposta(c, oggi, config["giorni_sollecito"], config["max_solleciti"])
    ]
    print("\nDa chiudere senza risposta: {}".format(len(chiudere)))
    for c in chiudere:
        print("  - {}  (python -m campagna segna {} persa)".format(c["nome"], c["id"]))

    print("\nPosti rimasti oggi: {}".format(
        regole.posti_rimasti(eventi, oggi, config["limite_giornaliero"])))


def main(argv=None):
    parser = argparse.ArgumentParser(prog="campagna", description=__doc__)
    sub = parser.add_subparsers(dest="comando", required=True)
    sub.add_parser("prepara", help="prepara le bozze di oggi").set_defaults(func=prepara)
    s = sub.add_parser("segna", help="registra un evento su un contatto")
    s.add_argument("id")
    s.add_argument("evento", help="/".join(EVENTI))
    s.set_defaults(func=segna)
    sub.add_parser("report", help="riepilogo e cose da fare").set_defaults(func=report)
    args = parser.parse_args(argv)
    args.func(args)
