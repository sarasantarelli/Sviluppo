# Campagna clienti

Gestisce una campagna di acquisizione clienti per Santarelli Consulting: chi contattare, che messaggio mandare, quando sollecitare, chi ha risposto. Python senza dipendenze esterne.

**Non invia nessuna mail.** Prepara le bozze, tu le rivedi e le mandi, poi registri l'invio. Così non parte niente senza il tuo ok.

## Come si usa

```
cp dati/contatti.example.csv dati/contatti.csv     # poi metti i contatti veri
python -m campagna prepara                         # bozze di oggi in uscita/AAAA-MM-GG/
python -m campagna segna <id> inviata              # dopo aver mandato la mail
python -m campagna segna <id> risposta             # quando qualcuno risponde
python -m campagna report                          # riepilogo e cose da fare
```

Eventi per `segna`: `inviata`, `sollecito`, `risposta`, `proposta`, `chiusa`, `persa`, `optout`.

`report` mette in cima chi ha risposto: è l'unico punto in cui devi intervenire.

## Regole già dentro

| Regola | Effetto |
|---|---|
| Senza `fonte` (dove è pubblicato l'indirizzo) | Non prepara la bozza |
| Segmento `privato` | Escluso, scrive solo a attività e professionisti |
| `dati/optout.txt` (indirizzo o dominio per riga) | Mai più contattato. `segna <id> optout` lo aggiunge da solo |
| Limite giornaliero (15) | Si ferma dopo 15 messaggi al giorno |
| Sollecito dopo 5 giorni, uno solo | Poi il contatto va chiuso senza risposta |
| Ogni messaggio ha firma e riga "no grazie" | Chi non vuole scrive e basta |

I valori si cambiano in `config/campagna.json` (copia di `campagna.example.json`).

## Contatti

Colonne di `dati/contatti.csv`: `id, nome, segmento, comune, email, telefono, fonte, stato, ultimo_contatto, solleciti, note`.
I segmenti con un testo dedicato sono in `config/segmenti.json` (`commercialista`, `consulente_lavoro`, `amministratore_condominio`). Gli altri usano il testo `default`. Per aggiungerne uno basta una voce in quel file.

I contatti veri, le bozze e il registro degli eventi stanno solo sul tuo computer: `dati/`, `uscita/` e `config/campagna.json` sono esclusi da Git.

## Test

```
python -m unittest discover -s tests
```
