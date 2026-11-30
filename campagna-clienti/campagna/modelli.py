"""Stati e campi dei contatti."""

STATI = (
    "da_contattare",
    "inviata",
    "risposta",          # ha risposto: qui interviene Sara
    "proposta",
    "chiusa",
    "persa",
    "nessuna_risposta",
    "optout",
)

CAMPI = [
    "id",
    "nome",
    "segmento",
    "comune",
    "email",
    "telefono",
    "fonte",              # dove è pubblicato l'indirizzo (obbligatorio per scrivere)
    "stato",
    "ultimo_contatto",    # AAAA-MM-GG
    "solleciti",
    "note",
]

# Eventi che si possono registrare con "segna" e lo stato che ne risulta.
EVENTI = {
    "inviata": "inviata",
    "sollecito": "inviata",
    "risposta": "risposta",
    "proposta": "proposta",
    "chiusa": "chiusa",
    "persa": "persa",
    "optout": "optout",
}
