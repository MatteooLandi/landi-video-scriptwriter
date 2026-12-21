# Prova fissa: italiano parlato

Misura quanto un controllo becca le frasi che nessuno direbbe a voce. Va rifatta
quando cambiano le regole di scrittura o il reviewer Voice. `[proposta di Claude]`

1. Il reviewer riceve solo `bozza.md`. Non legge `attese.json` e questa cartella
   oltre la bozza.
2. Le righe che segnala si salvano in un file, un `Module` per riga.
3. `python3 punteggio.py segnalate.txt` conta il risultato, e con l'opzione
   `--linter` si misura da solo `voice-lint.py`.

Le frasi sono inventate. Le "correzioni" derivano dal principio 27 di
`02-writing-principles.md`, che il reviewer legge: dicono se applica cio' che e'
gia' scritto. Le "mai viste" dicono se generalizza, quindi non vanno copiate in
`11-italiano-parlato.md`.

## Righe aggiunte il 2026-12-21

- Body 19-23 sono cinque correzioni di Matteo della famiglia 5 di `11-italiano-parlato.md`, generalizzate senza dati del cliente.
- Body 24-25 sono due frasi buone, per misurare i falsi allarmi.
- `voice-lint.py` da solo trova 0 su 5 delle nuove sbagliate e segnala 0 su 2 delle nuove buone.
- Il Voice reviewer in cieco ha preso 5 su 5 delle nuove sbagliate e 0 su 2 delle nuove buone, nella misura del 2026-12-21 qui sotto.

## Ultima misura

2026-12-02 `[verificato: una sola esecuzione]`. Reviewer Voice: 8 su 8 mai viste,
2 su 2 dalle correzioni, 0 buone segnalate su 8. `voice-lint.py` da solo: 0 su 10
sbagliate. Frasi e regole nuove sono state scritte insieme dalla stessa mano,
quindi il risultato e' ottimista: la misura che conta usa frasi riscritte da
Matteo su script veri.

2026-12-21 `[verificato: una sola esecuzione]`, Reviewer Voice su una bozza di 25 righe.

- Mai viste: 8 su 8.
- Dalle correzioni: 7 su 7.
- Buone segnalate per errore: 0 su 10.
- L'agente ha fatto 4 chiamate in tutto, e non ho verificato quali file ha aperto.
- Le cinque frasi nuove nascono dalle regole che il reviewer legge, quindi il risultato è ottimista come quello del 2026-12-02.
