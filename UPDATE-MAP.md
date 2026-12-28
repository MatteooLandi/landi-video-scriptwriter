# Mappa di Aggiornamento

Risposta breve alla domanda "cosa posso aggiornare?": **tutto**. Niente e'
bloccato. L'architettura a file separati esiste proprio per farti modificare una
cosa senza toccarne altre.

Distinzione utile:
- **Modifica locale:** tocchi un solo file, zero effetti sul resto.
- **Modifica strutturale:** tocchi l'orchestrazione in `SKILL.md` (il workflow, i
  trigger, i non-negoziabili). Si puo' fare, ma cambia il comportamento generale,
  quindi valutala con piu' attenzione.

---

## Dove aggiornare cosa

| Vuoi aggiornare... | Apri | Tipo |
|---|---|---|
| Un format esistente (struttura, esempio, do/don't) | `references/formats/NN-nome.md` | locale |
| Aggiungere un nuovo format | nuovo `references/formats/NN-nome.md` + una riga in `references/05-format-selector.md` | conteggio dei format in `SKILL.md`, elenco in `references/formats-guide.md`, `CHANGELOG.md` |
| Regole/logiche degli hook | `references/01-hook-system.md` (e `hook-types-library.md` per i tipi) | locale |
| Swipe file hook (formule EN, principi IT) | `references/hook-swipe-file.md` | `01-hook-system.md` §4 se introduce una tecnica nuova, `SKILL.md` mappa reference |
| Regole di scrittura, anti-AI, scoring, produzione | `references/02-writing-principles.md` | locale |
| Voce e persona del parlato (brand, founder, narratore, creator cliente o attore) | `references/02-writing-principles.md` §1.1 | `SKILL.md` se cambia il vincolo generale |
| Continuita' del discorso, giunture tra blocchi, ritmo, aforismi, passivo, struttura del blocco, lettura ad alta voce | `references/10-parlato-ritmo-e-ponti.md` | `SKILL.md` non-negoziabili, `references/07-review-gates.md`, `references/08-anti-patterns.md`, `scripts/voice-lint.py`, fixture `06-ponti-ritmo-clean.md` |
| Lista bianca dei ponti ammessi nel parlato | `references/10-parlato-ritmo-e-ponti.md` R3 | `references/07-review-gates.md` sez. Lista pattern + `APPROVED_BRIDGES` in `scripts/voice-lint.py`, che devono restare identici |
| Galleria degli anti-pattern (AP-NN) | `references/08-anti-patterns.md` | `references/07-review-gates.md`, `scripts/voice-lint.py` se il pattern e' deterministico, fixture in `fixtures/` |
| Standard anti AI-slop del Brain aggiornato (`landi-system/docs/anti-ai-slop-writing-standard.md`) | `references/02-writing-principles.md` (principi 15-17 e 20-23) | `SKILL.md` non-negoziabili, `references/08-anti-patterns.md`, `references/07-review-gates.md`, `scripts/voice-lint.py` per i pattern deterministici, fixture in `fixtures/` |
| Category entry point, formule generiche, residui assistente | `references/08-anti-patterns.md` | `SKILL.md`, `02-writing-principles.md`, `07-review-gates.md`, reviewer Voice, `scripts/voice-lint.py`, fixture |
| Le due fermate con Matteo: scheda di scelta (angolo, idea, format, struttura), script in chat da approvare, registro delle scelte | `references/12-umano-nel-loop.md` | `SKILL.md` passi 3, 4, 6b, 7 e non-negoziabili, `references/05-format-selector.md` sez. "Guidare l'utente", `references/03-output-contract.md` (intro), `references/07-review-gates.md` sez. "Prima della bozza", `CHANGELOG.md` |
| Review dell'esperto di vendita prima del sì sullo script (in BOZZA): regole di Georgi, quando gira, forma del report | `references/14-review-esperto-vendita.md` | `.claude/agents/sales-reviewer-landi.md`, `SKILL.md` passo 6b e mappa dei reference, `references/12-umano-nel-loop.md` sez. "Controlli prima di mostrarla", `references/07-review-gates.md` sez. "Prima della bozza", `README.md`, `CHANGELOG.md` |
| Il dubbio cade sugli altri prodotti, mai sul nostro | `references/02-writing-principles.md` principio 34 | `references/11-italiano-parlato.md` tabella, `references/13-non-negoziabili.md`, `references/01-hook-system.md` checklist, `references/07-review-gates.md` Gate 2, reviewer Voice, nel Brain `docs/scrivere-ads.md` e `landi-static-ads-writer/references/02-headline-craft.md`, `CHANGELOG.md` |
| Hook che parte da un'ossatura esistente, scena che non si ferma a metà | `references/01-hook-system.md` §6.0a | `SKILL.md` passo 5, `references/07-review-gates.md` Gate 2, `concept-da-vincente` nel Brain, `CHANGELOG.md` |
| Framework diverso per ogni hook e contenuti organici da replicare | `references/01-hook-system.md` §3 e §6.0 | `SKILL.md`, `references/07-review-gates.md` Gate 2, `references/hook-types-library.md`, `CHANGELOG.md` |
| Quello che non è stato detto prima non si dà per noto: regola generale e forme in italiano | `references/02-writing-principles.md` principio 33 | `references/11-italiano-parlato.md` famiglia 5, `references/10-parlato-ritmo-e-ponti.md` R10, `references/07-review-gates.md` Gate 3, reviewer Voice, `evals/italiano-parlato/`, `CHANGELOG.md` |
| Il blocco prodotto: cosa è, come funziona, perché funziona, e riuso dai best performer | `references/02-writing-principles.md` principio 32 | `SKILL.md` passo 6, `references/swipe-video/README.md`, `CHANGELOG.md` |
| Realismo di storia e scene per il target: buyer persona e situazioni trigger letti prima di scrivere, test per scena, marca "proposta, senza fonte nella ricerca" | `references/02-writing-principles.md` principio 31 | `SKILL.md` passo 2f e non-negoziabili, `references/12-umano-nel-loop.md`, `references/03-output-contract.md` sez. "Cosa far vedere", `references/06-broll-generation.md` checklist, `references/07-review-gates.md` Gate 4, `CHANGELOG.md` |
| Formato di output, colonne, selling block | `references/03-output-contract.md` | locale |
| Una azione per riga nelle celle e nei props, gesti e pause di chi recita in `Cosa far vedere`, immagine di esempio nei props | `references/03-output-contract.md` sez. "Formattazione delle celle" e "Props per prove visive e metafore" | locale |
| Aggiunte visive, compatibilita' con il format e link alle clip nelle note per l'editor | `references/03-output-contract.md` sez. "Note per Editor" | `SKILL.md`, `references/06-broll-generation.md`, `references/07-review-gates.md`, `CHANGELOG.md` |
| Scala del pubblico nel parlato, prodotto introdotto prima di nominarlo, soglie flessibili nella CTA, on-screen dalla parte di chi guarda e ruolo nei dialoghi | `references/02-writing-principles.md` sez. "Dichiarare la scala del pubblico nel parlato" | locale |
| Testo on-screen diverso tra hook | `references/08-anti-patterns.md` AP-02 | `scripts/hook-lint.py` e `references/07-review-gates.md` Gate 2 |
| Module dell'hook senza spazi con etichetta (`Hook1_proprietarioStanco`, `Hook1_problemAware`) | `references/03-output-contract.md` sez. "Tabella 1 - Hooks" | `scripts/format-lint.py` (`MODULE_PATTERN`), `scripts/hook-lint.py` (nome delle righe `(per editor)` e `_short`), `references/01-hook-system.md` §8b, fixture `08` e `09` |
| Celle brevi e schematiche, a capo dopo ogni frase, comprensibili a tutti | `references/03-output-contract.md` sez. "Formattazione delle celle" | locale |
| Comprensibilita' istruzioni produttive, Flesch-Vacca, regole visual/editor | `references/03-output-contract.md` sez. "Comprensibilita'" | locale |
| Props comuni per prove visive e metafore | `references/03-output-contract.md` sez. "Props per prove visive e metafore" | `SKILL.md` per il vincolo generale |
| Formattazione speciale per un certo format | blocco `Regole di formattazione specifiche` nel format + nota in `03-output-contract.md` | locale |
| Testata del brief, formattazione delle celle Notion, numeri adattabili | `references/03-output-contract.md` sez. "Testata del brief", "Formattazione delle celle", "Numeri adattabili" | locale |
| La risposta risponde alla domanda, referente esplicito, parole che calibrano | `references/02-writing-principles.md` principio 26 | locale |
| Obiezione decisiva nel parlato, primo incontro col prodotto, termini interni spiegati | `references/02-writing-principles.md` principio 28 | `SKILL.md`, `references/07-review-gates.md`, standard Brain `landi-system/docs/anti-ai-slop-writing-standard.md` |
| Awareness classificata dall'apertura, non dal prodotto nel finale | `references/01-hook-system.md` §1 | `references/07-review-gates.md` |
| Intervista a due voci in split-screen, Us vs Them in forma di intervista | `references/formats/10-street-interviews.md` e `references/formats/13-us-vs-them.md` | locale |
| Hook short che parte dal body, hook a domanda esplicita | `references/01-hook-system.md` §8a e §8b | locale |
| Differenza concettuale tra hook (idea d'ingresso, non solo look) | `references/01-hook-system.md` §3 | `SKILL.md` |
| Voce del personaggio, lessico del target, tu e voi, prodotto dopo una reazione umana, concreto al posto dello slogan | `references/02-writing-principles.md` principio 27 | locale |
| CTA a basso attrito ("senza impegno") | `references/02-writing-principles.md` principio 10 | locale |
| Scritte fisse una volta sola, tag di target compatto, importi di esempio plausibili | `references/03-output-contract.md` sez. "Testata del brief" e "Numeri adattabili" | locale |
| Regole italiano/inglese US, keyword, slang | `references/04-bilingual-it-us.md` | locale |
| Qualita' transcreation IT/US | `references/04-bilingual-it-us.md` | `02-writing-principles.md`, `07-review-gates.md`, reviewer Voice, `scripts/voice-lint.py` per pattern ad alta precisione |
| Struttura brand, manifest, learnings, priorità verbatim | `references/00-brand-lookup.md` | locale |
| B-roll (indicazioni o prompt AI) | `references/06-broll-generation.md` | locale |
| Libreria B-roll standard del brand | `references/09-standard-broll-library.md` | locale |
| Ricerca web, fonte attribution, fallback info mancanti | questo file (`SKILL.md` step 2 sez. d) | locale |
| Gate review, lista pattern voice, soglie, fact-vs-flavor | `references/07-review-gates.md` | locale (i linter Python leggono da qui) |
| Claim flag (numeri/% senza fonte) | `references/07-review-gates.md` §Gate 4 + `docs/claim-strategy.md` (Brain) | reviewer Grounding, receipt `## Claim Flag` |
| Linter meccanici (parole flaggate, pattern regex) | `scripts/{voice,hook,format}-lint.py`, da sincronizzare con `07-review-gates.md`; `scripts/check-voice-patterns-sync.py` segnala le differenze della lista Voice | locale |
| Reviewer agent (voice/grounding) | `.claude/agents/voice-reviewer-landi.md`, `.claude/agents/grounding-reviewer-landi.md` | locale |
| Enforcement Stop hook (advisory ↔ bloccante) | `.claude/hooks/gate-check.py` — vedi `07-review-gates.md` sez "Upgrade a bloccante" | strutturale |
| Come si attiva la skill (trigger, parole affini) | `SKILL.md` (frontmatter `description`) | strutturale |
| Il workflow o i non-negoziabili | `SKILL.md` | strutturale |
| La versione per ChatGPT/Gemini | `PORTABLE-master-prompt.md` | locale |

Regola pratica: dopo aver modificato un reference file, se hai cambiato qualcosa
che riguarda il workflow generale, riallinea `SKILL.md` e
`PORTABLE-master-prompt.md`.

---

## Aggiungere un nuovo format (checklist)

1. Scrivi `references/formats/NN-nome.md` (Cos'e', Perche' funziona, Come
   funziona, Struttura, Esempio, Do's & Don'ts, chi interpreta).
2. Aggiungi una riga in `05-format-selector.md` (quando usarlo, chi interpreta,
   costo, durata, file) e, se serve, la famiglia di densita' B-roll.
3. Se richiede una formattazione di output diversa, aggiungi il blocco
   `Regole di formattazione specifiche`.
4. Aggiorna il conteggio dei format in `SKILL.md` (descrizione, passo 4, mappa
   dei reference), l'elenco in `references/formats-guide.md` e `CHANGELOG.md`.
5. Un format nuovo passa da `landi-skill-builder`: ogni campo che Matteo non
   ha detto si scrive `inferito` con la base citata, oppure resta
   `da definire con Matteo`.

---

## Miglioramento continuo (da performance e feedback)

La skill e' pensata per migliorare con i tuoi dati reali:

1. Condividi uno script con la sua performance o un feedback.
2. La skill estrae solo cio' che e' generalizzabile: pattern ricorrenti,
   opportunita' strategiche, warning.
3. Propone di scriverlo in `learnings.md` (brand o prodotto) secondo lo schema in
   `00-brand-lookup.md`, con changelog.
4. Se un apprendimento e' cosi' solido da diventare regola, si promuove nel
   reference file giusto (es. una regola hook in `01-hook-system.md`).

Cosi' i learnings restano puliti (niente copie, niente ripetizioni) e le regole
evolvono in modo tracciato.

---

## Cosa NON e' "non aggiornabile", ma va maneggiato con cura

Nessun file e' immutabile. Gli unici punti che, se cambi, hanno effetti a catena:
- i **trigger** in `SKILL.md` (se li tocchi male, la skill smette di attivarsi
  quando serve o si attiva a sproposito);
- i **non-negoziabili** (sono i vincoli che tengono coerente ogni output);
- il **contratto di output** (se lo cambi, cambiano tutti i brief prodotti).
Puoi modificarli quando vuoi: sappi solo che si riflettono su tutto.

---

*Skill di Matteo Landi. LinkedIn: https://www.linkedin.com/in/matteolandidigital/*
