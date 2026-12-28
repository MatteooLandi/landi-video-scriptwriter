# 16 - Lettura per fase (in prova)

Versione in prova dal 2026-12-28, non ancora approvata (`proposta di Claude`, la prova ha l'ok di Matteo).

Serve a non dimenticare regole.

Si apre solo quello che serve alla fase in corso, e a fine fase si rilegge la lista di controllo con il testo davanti.

Le regole restano tutte, cambia il momento in cui si leggono.

## Come si usa

1. Prima di iniziare una fase apri solo i file e le sezioni della sua riga. Una sezione si apre cercando il suo titolo.
2. Non aprire in anticipo i file delle fasi dopo.
3. A fine fase fai il controllo indicato, un punto alla volta, sul testo appena scritto. Correggi e ricontrolla solo il punto che non passava.
4. Passa alla fase dopo solo quando il controllo è pulito.

Per esempio, mentre scrivi gli hook il contratto di output resta chiuso.

Finiti i cinque hook, rileggi "I 6 loop killer" e "Checklist hook" e li passi uno per uno.

## Le fasi

| Fase | Passi di `SKILL.md` | Si apre | Controllo a fine fase |
|---|---|---|---|
| Contesto | 1, 2 | `00-brand-lookup.md`, i file elencati da `contesto-brand.py`, `04-bilingual-it-us.md` | persona, situazione trigger, parole dei clienti e stato dei claim sono trovati o segnalati come mancanti |
| Scelta | 3, 4 | `12-umano-nel-loop.md` fino a "Esempio di scheda", `05-format-selector.md`, il file del format scelto, `02-writing-principles.md` 1.1, 5, 6 e 31 | angolo, idea, format, struttura e chi parla sono scelti |
| Hook | 5 | `13-non-negoziabili.md`, `15-pattern-dai-brief.md`, `swipe-video/README.md` e le schede vicine, `01-hook-system.md` 1, 2, 3, 5, 6 e 7, `02-writing-principles.md` 1, 2, 7, 33 e 34, `hook-swipe-file.md` per parti | `01-hook-system.md` 8a, 9 e 10 su ognuno dei cinque hook |
| Body | 6 | `10-parlato-ritmo-e-ponti.md` da R1 a R9, `02-writing-principles.md` 3, 11, 12, 13, 14, 15, 16, 22 e 32, più 28, 29 e 30 se l'angolo parte dal problema, `formats-guide.md` 2.8, 3.6 e 5.5 | `10-parlato-ritmo-e-ponti.md` R10 e "Riassunto operativo" su ogni blocco |
| Bozza in chat | 6b | `12-umano-nel-loop.md` da "Fermata 2", `07-review-gates.md` "Prima della bozza", `11-italiano-parlato.md` | `voice-lint.py`, `ai-slop-lint.py --tipo video`, fatti e scene controllati a mano |
| Compilazione | 7 | `03-output-contract.md`, `01-hook-system.md` 4 e 8, `02-writing-principles.md` 8, 9 e 10, `06-broll-generation.md` solo se richiesto | `format-lint.py` e `hook-lint.py` |
| Consegna | 8 | `07-review-gates.md`, `02-writing-principles.md` 4, `formats-guide.md` 6.2, `08-anti-patterns.md` | i quattro gate con le ricevute |

Gli altri principi di `02-writing-principles.md` e le altre sezioni di `formats-guide.md` si aprono come dice il loro indice, nella fase in cui servono.
