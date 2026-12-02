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

## Ultima misura

2026-12-02 `[verificato: una sola esecuzione]`. Reviewer Voice: 8 su 8 mai viste,
2 su 2 dalle correzioni, 0 buone segnalate su 8. `voice-lint.py` da solo: 0 su 10
sbagliate. Frasi e regole nuove sono state scritte insieme dalla stessa mano,
quindi il risultato e' ottimista: la misura che conta usa frasi riscritte da
Matteo su script veri.
