# 11 - L'italiano che nessuno direbbe a voce

Serve al Voice reviewer e a chi scrive, per gli output in italiano. La richiesta
e' di Matteo `[dichiarato: Matteo, 2026-12-02]`: "come facciamo ad assicurarci che
i principi di scrittura in italiano vengano seguiti?". Matteo ha confermato il
controllo su calchi, burocratese e frasi da brochure e lo ha esteso alle static
ads `[dichiarato: Matteo, 2026-12-28]`. Gli esempi delle prime quattro famiglie
restano una prima stesura `[proposta di Claude]`.

La quinta viene dalle correzioni di Matteo su una prova prima/dopo
`[dichiarato: Matteo, 2026-12-21]`.

La domanda per ogni frase del parlato: **la direbbe cosi' a un'amica al
telefono?** Se no, si riscrive con le parole che userebbe.

## 1. Calchi dall'inglese

Frasi con parole italiane e costruzione inglese.

| Scritto | Detto |
|---|---|
| "Ho realizzato che" | "Mi sono accorta che" |
| "Sono super eccitata di mostrarvelo" | "Non vedo l'ora di farvelo vedere" |
| "Ti supporta durante la giornata" | "Ti aiuta tutto il giorno" |
| "Questo e' il perche' lo uso" | "Per questo lo uso" |
| "Prenditi il tempo per te stessa" | "Fermati dieci minuti" |
| "Lavo le mie mani" | "Mi lavo le mani" |

Elenco dei calchi scritti piu' formali: `docs/ai-slop-glossary.md` 2.12 del Brain.

## 2. Burocratese

Forme da modulo o da libretto di istruzioni.

| Scritto | Detto |
|---|---|
| "Al fine di" | "Per" |
| "E' possibile regolare" | "Puoi regolare" |
| "E' dotato di" | "Ha" |
| "Nel momento in cui" | "Quando" |
| "Mediante il tasto" | "Col tasto" |
| "Provvede a spegnersi" | "Si spegne da solo" |
| "Presso la tua abitazione" | "A casa tua" |

## 3. Frasi da brochure

Descrivono un'impressione senza dire cosa succede. Si sostituiscono col gesto o
col fatto che si vede.

| Scritto | Detto |
|---|---|
| "Un alleato prezioso per la tua routine" | cosa fa e quando lo usi |
| "Regalati un momento di puro benessere" | il momento concreto: "la sera, dopo la doccia" |
| "Nata per le giornate piene" | "se sei sempre di corsa" |
| "Un'esperienza avvolgente" | cosa si sente sulla pelle, al tatto, al naso |

## 4. Grammatica da traduzione

- Soggetto ripetuto dove l'italiano lo toglie: "Io uso questo e io mi trovo
  bene" diventa "Lo uso e mi trovo bene".
- Possessivi inutili: "metto il mio telefono nella mia borsa" diventa "metto il
  telefono in borsa".
- Gerundio in apertura: "Utilizzandolo ogni sera," diventa "Se lo usi ogni sera,".
- Avverbio messo dove lo mette l'inglese: "Ha davvero totalmente cambiato" diventa
  "E' cambiato tutto", oppure il fatto che e' cambiato.

## 5. Riferimenti che chi ascolta non ha ancora

Chi guarda il video non puo' tornare indietro, quindi una frase che rinvia a qualcosa di non detto prima suona come uscita dal nulla.

La regola generale e' il principio 33 di `02-writing-principles.md`: quello che non e' stato detto prima non si dà per noto.

Per ogni frase ci si chiede se chi ascolta sa gia' a cosa o a chi ci si riferisce, e gli esempi stanno nella tabella in fondo.

- Un gesto, un oggetto o una marca citati come gia' noti si presentano alla prima menzione, con cosa sono e a cosa servono.
- "Un'altra marca", "un altro modello" e "anche l'altro" presuppongono un primo nominato, e se nello script non c'e' si nomina o si scrive "una marca specifica".
- Un numero, una spia o una scritta si chiamano con quello che indicano, quindi "la temperatura" e non "il numero sul display". `[dichiarato: Matteo, 2026-12-28]`
- Una persona si nomina, perche' "il tuo" o "il mio" detti di un figlio suonano riferiti a un oggetto e "tuo figlio" no.
- Col prodotto in mano si dice "questo", perche' "uno" ha il tono di un catalogo.
- Un verbo si usa nel senso che ha con quel soggetto.
- Un vantaggio che chi ascolta da' per scontato si dice con il motivo per cui scontato non e', senza nominare marche concorrenti, e il claim sul prodotto passa dal Gate 4.

## Cosa non si tocca

- Le parole vere dei clienti presenti in `verbatim.md` (si puo' ritmarle per la
  bocca, principio 1 di `02-writing-principles.md`).
- Il lessico che il target usa davvero, anche quando e' inglese o tecnico
  (principio 27).
- Il registro del personaggio dichiarato nel brief.
- Le forme dei suoi annunci che hanno funzionato (`swipe-video/`).

## Dalle correzioni di Matteo

Le prime correzioni stanno nel principio 27 di `02-writing-principles.md`. Quando
Matteo riscrive a mano una frase, la coppia si aggiunge qui con la data, e una
frase simile entra nella prova in `evals/italiano-parlato/`.

| Data | Prima | Dopo | Perche' |
|---|---|---|---|
| 2026-12-21 | "Poi aspetto che la zuppa scenda." | "Poi aspetto che la zuppa si raffreddi." | Il verbo non esiste con quel soggetto e chi ascolta non capisce. |
| 2026-12-21 | "La prova del cucchiaino la faccio lo stesso." | "Assaggio un cucchiaino per sentire se scotta, e lo faccio lo stesso." | Un gesto detto come gia' noto sembra uscito dal nulla. Alla prima menzione si dice cos'e' e a cosa serve. |
| 2026-12-21 | "Ho preso uno scaldavivande portatile." | "Ho preso questo scaldavivande portatile." | Col prodotto in mano si indica, "uno" e' da catalogo. |
| 2026-12-21 | "E se il tuo termos e' di un'altra marca?" | "E se il tuo termos e' di una marca specifica?" | "Un'altra" presuppone una marca gia' nominata, e nello script non c'e'. |
| 2026-12-21 | "Se anche il tuo rifiuta il pranzo freddo, scrivimi." | "Se anche tuo figlio rifiuta il pranzo freddo, scrivimi." | "Il tuo" riferito a una persona suona come un oggetto. Le persone si nominano. |
| 2026-12-21 | "La temperatura sul display e' quella del cibo." | "La temperatura sul display e' esattamente quella del cibo. Sembra scontato, ma non tutti i prodotti sono affidabili, segnano una temperatura e il cibo e' qualche grado sotto." | Un vantaggio che sembra scontato si dice con il motivo per cui non lo e'. La frase sugli altri prodotti e' di Matteo e nei file non ha una fonte, il claim sul prodotto va verificato al Gate 4. |
| 2026-12-28 | "Non mi fidavo del numero sul display, cosi' ho messo un termometro nella zuppa." | "Con quello che avevo prima la zuppa restava tiepida. Con questo ho misurato la temperatura, ed e' giusta." | "Il numero" non dice che cosa indica. In piu' la frase mette in dubbio il nostro prodotto (principio 34). La correzione e' di Matteo, la frase nuova e' `[proposta di Claude]`. |

Le righe del 2026-12-21 vengono da una prova prima/dopo su due brief veri e sono
generalizzate, senza dati del cliente.
