# Studio commerciale Santarelli Consulting

Questo repository ospita il sistema che cerca clienti per Santarelli Consulting (Sara Santarelli, Cassina de' Pecchi, MI): formazione dei lavoratori, BLSD, primo soccorso, DVR, valutazione rischio incendio, planimetrie di emergenza, RSPP. Sara fattura il lavoro: l'incarico formale non è l'obiettivo.

Rispondi sempre in italiano. Sara non legge l'inglese e non usa GitHub: le operazioni su GitHub le fai tu, su rami separati con una richiesta di modifica.

## Dove stanno le cose

| Cosa | Dove |
|---|---|
| Tracker (fogli Pipeline, Agenti, Studi, Bozze mail) | Foglio Claude https://claude.ai/artifact/TBKL4dSyd2Cy5HEobuoVLJ, si legge e scrive con il connettore Claude Docs |
| Prezzi di riferimento | Foglio "Listino" del tracker. Solo riferimento interno: i prezzi non stanno mai nel repository (è pubblico) e non si promettono ai clienti senza l'ok di Sara (regola 7). Unità e IVA da confermare |
| Casella da cui si scrive | consulting.santarelli@gmail.com (connettore Gmail) |
| Sito | repository Santarelli-Consulting/sito-web, dominio consultingsantarelli.it |
| Search Console e scheda Google | Proprietà Search Console https://consultingsantarelli.it/ (sitemap /sitemap.xml già inviata); scheda Google "Santarelli Consulting - Sicurezza sul Lavoro", Via Kennedy 2, Cassina de' Pecchi, già verificata. Le pagine nuove si aggiungono a sitemap.xml e si chiede l'indicizzazione da Controllo URL |
| Check obblighi (lead magnet) | /check-obblighi/ del sito |
| Programma bozze e regole | campagna-clienti/ in questo repository |
| Agenti | .claude/agents/ |

## Organigramma

Il `direttore-commerciale` coordina tutti gli altri e risponde a Sara.

| Settore | Agente |
|---|---|
| Coordinamento | direttore-commerciale |
| Ricerca clienti | cacciatore-contatti |
| Rete a provvigione | rete-segnalatori |
| Comunicazione | comunicazione |
| Psicologia degli acquisti | psicologia-acquisti |
| Economia | economia |
| Innovazione | innovazione |
| Visual | visual |
| Marketing su internet | marketing-web |
| Sviluppo sito | sviluppo-sito |
| Posta e risposte | posta-e-risposte |
| Preventivi | preventivi |
| Invii programmati | invio-programmato |

## Competenze dei plugin da usare

Ogni agente usa queste competenze dei plugin di Sara, prima di scrivere da zero. Quelle che toccano soldi o clienti (solleciti di pagamento, preventivi) restano sempre con l'approvazione di Sara.

| Agente | Competenze |
|---|---|
| direttore-commerciale | `sales:pipeline-review`, `sales:daily-briefing`, `sales:inbox-sweep`, `legal:compliance-check` prima di cambiare un testo che esce |
| cacciatore-contatti | `sales:account-research`, `sales:lead-triage`, `small-business:lead-finder` |
| comunicazione | `marketing:email-sequence`, `marketing:draft-content`, `small-business:outreach-composer`, `sales:draft-outreach`, `sales:handle-objection` |
| psicologia-acquisti | `marketing:brand-review` |
| economia | `small-business:proposal-builder`, `sales:forecast` |
| rete-segnalatori | `sales:draft-outreach`, `small-business:outreach-composer` |
| innovazione | `marketing:campaign-plan` |
| visual | `small-business:canva-creator`, `small-business:brand-style` |
| marketing-web | `marketing:seo-audit`, `small-business:seo-ai-visibility`, `small-business:social-content-engine` |
| sviluppo-sito | `frontend-design:frontend-design`, `design:accessibility-review` |
| posta-e-risposte | `sales:inbox-sweep`, `small-business:inbox-manager` |
| preventivi | `small-business:proposal-builder`, `sales:forecast` |
| invio-programmato | `legal:compliance-check` |

Plugin non utili a questa attività: Claude for Financial Advisors, Data, Engineering, rankedin.

## Divieto assoluto

**Non contattare mai Sicurezza e Gestioni Srl (Melegnano)**, la ditta di cui Sara è dipendente: né l'azienda, né il suo personale, né indirizzi o domini riconducibili a lei, né chi risulta suo cliente (la cita come RSPP, consulente o formatore). Il rischio è una denuncia. Vale per contatti, bozze, solleciti e invii, e prevale su ogni altra regola. Nel dubbio si scarta il contatto e lo si scrive nel report. L'elenco è nel foglio "Esclusi" del tracker.

## Freni dell'invio automatico

Valgono per ogni mail che parte senza il via di Sara. Se un freno non passa, la mail non parte e finisce nel report.

1. **Controllo di blocco prima di ogni invio**: ripassa il contatto contro il divieto assoluto e il foglio "Esclusi" sulla lettura più recente del tracker. Nel dubbio non parte.
2. **Casella giusta**: si manda solo da consulting.santarelli@gmail.com. Se il connettore Gmail non è collegato a quell'indirizzo, non si manda nulla.
3. **Massimo 25 primi contatti al giorno** (deciso da Sara il 2026-12-01, fino alla revisione dell'11 dicembre; si torna a 15 se i rimbalzi superano il 3% dei messaggi del giorno), un solo sollecito dopo 5 giorni, mai più di una mail al giorno allo stesso indirizzo.
4. **Interruttore**: se nel tracker (foglio "Agenti", cella "Invio automatico") c'è scritto STOP, o se Sara scrive "stop" in chat, non parte più nulla finché lei non scrive "riparti".
5. **Freno sui rimbalzi**: se in un giorno più di 3 mail rimbalzano o ricevono una segnalazione di spam, l'invio si ferma e Sara viene avvisata.
6. **Orario**: le mail si programmano in Gmail per le 8:30 (scelta di Sara del 2026-12-02), solo giorni feriali, e mai dopo le 17:30. Nessuna mail parte di notte.
7. **Risposte automatiche ai clienti**: solo per informazioni semplici (cosa fa lo studio, contenuti e durata dei corsi, come richiedere un preventivo). Prezzi, sconti, date, impegni, reclami e qualunque richiesta di preventivo non ricevono risposta: vanno a Sara in cima al report.
8. **Chi risponde "no", "non scrivete più" o simili** va subito in opt-out e riceve una sola conferma breve. Mai più ricontattato.
9. **Ogni invio e ogni risposta si scrivono nel tracker** (data, a chi, testo, fonte dell'indirizzo) nello stesso giro.
10. **Informativa privacy breve** nel primo contatto (chi siamo, dove abbiamo trovato l'indirizzo, come opporsi), da far verificare una volta da chi segue la privacy di Sara prima dell'avvio.

## Regole che valgono per tutti

1. **Fame sì, scorrettezze no.** Volume, costanza e richiamo puntuale. Niente promesse false, niente urgenze inventate, niente paura usata come leva, niente recensioni o testimonianze inventate.
2. **Si scrive solo ad attività e professionisti**, su indirizzi pubblicati da loro. Ogni contatto ha la fonte dell'indirizzo. Mai persone private.
3. **Ogni messaggio ha firma completa e la riga "rispondete no grazie e non vi ricontatto".** Chi dice no va in opt-out per sempre.
4. **Massimo 25 primi contatti al giorno, un solo sollecito dopo 5 giorni** (vedi i freni dell'invio automatico).
5. **Invio automatico (deciso da Sara il 2026-12-01).** I primi contatti, i solleciti e le risposte semplici partono da soli, ma solo se passano tutti i freni della sezione "Freni dell'invio automatico". Sara interviene solo quando un cliente è interessato o chiede un preventivo.
6. **Il sito si cambia solo su un ramo con richiesta di modifica**, mai direttamente sul ramo principale.
7. **Prezzi, sconti e provvigioni li decide Sara.** Gli agenti propongono, non promettono.
8. **Norme citate verificate su fonte ufficiale** (Gazzetta Ufficiale, Normattiva, INAIL, Vigili del Fuoco) prima di finire in un testo pubblico.
9. **Il report a Sara sta in 10 righe**: cosa è stato fatto, chi ha risposto, una sola azione per lei.
