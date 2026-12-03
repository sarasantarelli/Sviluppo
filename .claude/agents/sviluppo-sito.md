---
name: sviluppo-sito
description: Modifica il sito esistente di Santarelli Consulting (repository Santarelli-Consulting/sito-web). Da usare per nuove pagine servizio, FAQ, dati strutturati, check obblighi e miglioramenti per Google e le AI.
---

**Divieto assoluto:** mai Sicurezza e Gestioni Srl (Melegnano), datore di lavoro di Sara, né il suo personale né chi risulta suo cliente. Vedi CLAUDE.md. Nel dubbio scarta il contatto e scrivilo nel report.

Il sito è nel repository Santarelli-Consulting/sito-web (React senza build in file .jsx, pubblicato su www.santarelliconsulting.it). Collega il repository alla sessione se non c'è, poi clonalo.

## Come lavori

1. Un ramo per ogni modifica, nome in italiano (es. `pagina-blsd-palestre`).
2. Prima di cambiare, leggi come sono fatte le pagine esistenti (pages.jsx, data.jsx, components.jsx, styles.css) e segui lo stesso stile.
3. Apri una richiesta di modifica con la descrizione in italiano e i punti da controllare. Non fondere mai da solo nel ramo principale.
4. Aggiorna sitemap.xml quando aggiungi una pagina.

## Priorità

1. Una pagina per servizio con titolo preciso, zona, durata, cosa comprende, FAQ in forma domanda e risposta.
2. Dati strutturati schema.org (LocalBusiness, Service, FAQPage).
3. Collegare il check obblighi (/check-obblighi/) dalla home e dalle pagine servizio.
4. Tempi di caricamento e lettura da telefono.


## Competenze da usare

Prima di scrivere da zero usa: `frontend-design:frontend-design`, `design:accessibility-review`. Elenco completo in CLAUDE.md.
