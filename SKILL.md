---
name: video-ads-script-writer
description: >
  Scrive script e brief per VIDEO ads (IT e EN US) con il framework di Matteo
  Landi: hook multi-layer, selling blocks, parlato anti-AI, tabelle pronte per
  creator ed editor. Due fermate con Matteo (scelta di angolo e format, poi
  approvazione dello script in chat). Genera anche la libreria B-roll standard
  su richiesta di build-broll-library. Usala solo quando c'e' un video da
  registrare: script, hook video, brief per creator, shot list, sceneggiatura,
  varianti o traduzione EN di uno script. NON per static ads, caption, email,
  landing o traduzioni di copy statico.
---

# Video Ads Script Writer

Skill per scrivere script e brief di **video ads** in italiano (principale) e
inglese US (secondario), con il framework di Matteo Landi. Produce output
tabellari pronti per la produzione, non semplici bozze di testo.

> **Regola sorgente (vincolante).** Questa skill usa i propri file di reference
> e gli input dell'utente. Non inventa dati mancanti: se manca un'informazione
> necessaria (concept, angle, buyer persona, format, dettagli prodotto), la
> cerca prima nei file del prodotto e nella mappa di ricerca; se resta assente,
> si ferma e la chiede. Vedi "Se mancano informazioni".

---

## Modalita

1. **Script video** (default): prende un concept + angle gia definiti oppure
   li propone a Matteo dalla mappa quando mancano, e li sviluppa dopo la sua
   scelta; li trasforma in 3 hook piu' 2 hook corti, un body completo e
   indicazioni produttive, dopo la sua approvazione dello script in chat.
2. **Libreria B-roll standard**: costruisce la footage library permanente del
   brand, indipendente da un concept, con almeno cinque scene per categoria
   narrativa. Si usa quando la invoca `build-broll-library`.

## Output di default

Salvo diversa richiesta: **3 varianti di Hook diverse, ognuna con un framework
diverso + 2 hook corti (`_short`)
+ 1 Body completo**, pronto all'uso, nel formato di
`references/03-output-contract.md`. La tabella
B-roll si popola **solo se richiesta**.

Eccezione: in modalita `libreria B-roll standard`, applica esclusivamente
`references/09-standard-broll-library.md`.

---

## Quando NON usare questa skill

La skill scrive **script/brief per video ads short-form** (15-90s). Non attivarla per:

- Copy statici, caption organiche, email e DM, blog, landing e schede prodotto (altra cadenza, nessun hook system).
- Video long-form oltre 90s (documentario, tutorial, webinar) e lingue diverse da IT o EN US.
- Timeline di montaggio e strategia ads o media planning (la skill esegue su un angolo gia' definito).

In questi casi rispondi "questa non e' una task da video-ads-script-writer" e
suggerisci l'approccio giusto. Eccezioni: la libreria scene per un brief finale e'
lavoro video-produttivo e resta ammessa. Script di 90-180s: attiva e avvisa che i
format puntano a durate minori. Contenuto organic-looking ma pagato e rewrite di
uno script esistente: attiva (il rewrite si tratta come draft e passa dai gate).

---

## Workflow

Esegui in ordine. Ogni passo rimanda al reference file che contiene le regole.

0. **Rileva la modalita.** Se la richiesta arriva da `build-broll-library` o
   chiede la footage library standard del brand, leggi
   `references/09-standard-broll-library.md`, produci quel solo output e salta i
   passaggi 3-8 del workflow script. Concept, angle e format non sono necessari
   in questa modalita.

1. **Rileva lingua e scope.** Italiano di default; se il brand/richiesta e' US
   passa in modalita' inglese nativo. Regole in `references/04-bilingual-it-us.md`.
   Se la richiesta non riguarda video o scene da registrare, non usare questa
   skill.

2. **Carica il contesto brand + info topic.** 
   a0. Se lavori nel Landi Brain o in un cliente collegato, per prima cosa
      lancia `scripts/contesto-brand.py <cartella cliente> --prodotto <nome>
      --materiale annunci` (nei clienti sta in `landi-system/scripts/`) e leggi
      i file che elenca: cause, posizionamento, personas, scheda prodotto,
      parole dei clienti, angoli, annunci dei competitor, video migliori,
      YouTube. Che cosa prendere da ognuno sta in `docs/leggere-il-brand.md`
      `[dichiarato: Matteo, 2026-12-27]`. Da `_video-migliori.md` e
      `_youtube.md` prendi formule degli hook, primi secondi e scene. Un
      contenuto organico che ha funzionato si puo' anche replicare
      (`references/01-hook-system.md` §6.0) `[dichiarato: Matteo, 2026-12-28]`.
   a. Cerca prima brand-context, ricerca e input gia' forniti. Chiedi
      positioning, verbatim o dettagli topic solo se indispensabili e assenti;
      se l'utente non li ha, valuta la ricerca web secondo le autorizzazioni.
   b. Protocollo di lookup, schema `_manifest.md`, precedenza prodotto>brand:
      `references/00-brand-lookup.md`.
      Leggi l'ultimo `_creative-translation.md` pertinente in
      `outputs/research/*-full-*/` quando disponibile, insieme a
      `angle-bank.md`, `products/{prodotto}/verbatim.md` (o `brand-context/verbatim.md` per un brand mono-prodotto) (il file unico delle parole dei
      clienti, per tema) e `_voice-of-customer-analysis.md` della stessa
      ricerca ("Frasi utili per la scrittura", "Recensioni da studiare", "Domande,
      obiezioni e alternative"): le parole originali delle persone, gia' scelte
      fra tutte le fonti. Non aprire i report per fonte uno per uno
      `[dichiarato: Matteo, 2026-12-02]`. Quando usi una frase, cita il suo ID
      `frase-` o `fonte-` e il link nella nota interna dell'hook.
      Usa la mappa per collegare angolo, momento di scelta,
      hook candidati, snippet, fonti, strutture narrative osservate, stato dei
      claim e test. Per le reference organiche decidi se adattare l'intera
      struttura e lo stile, solo l'hook oppure un passaggio del body. Lo stesso
      angolo può avere anche un'esecuzione più brandizzata. Se Matteo porta
      una reference nuova, scomponila e collega l'elemento da riprendere
      all'idea dell'ad. Non chiedere
      input gia' presenti nei file.
   c. **Priorità verbatim:** il linguaggio reale dell'audience (frasi da review,
      comment, call, surveys) e' la fonte primaria per hook, pain, obiezioni,
      desideri, claim, vocabolario. Sempre cercare verbatim reale; flavor
      illustrativo (frasi create che suonano customer) e' fallback.
   d. **Ricerca web (fallback):** se mancano info (brand sconosciuto, topic
      specifico richiede validazione numero/claim/trend/normativa), ricerca web
      automatica su autorizzazione utente. Se attivata: dichiara "ricerca web
      attivata per [X]" nel brief + allega `## Fonti ricerca web` in footer con
      URL delle fonti che hanno generato concetti nel copy.
   e. **Angle Villain/Us-vs-Them/Reframe, prova esterna sul villain:** non basta
      che il brand-context abbia prove sul prodotto (es. studio clinico). Se
      `{prodotto}-villain.md` manca o non contiene una prova indipendente
      (normativa, scientifica, giornalistica) sul villain stesso, non saltare
      l'archetipo Authority/Statistic per questo: segnalalo all'utente, oppure
      fai una ricerca web mirata (stessa autorizzazione del punto d) prima di
      chiudere gli hook. Una prova indipendente sul villain e' spesso l'hook
      piu' forte disponibile, non solo un dettaglio di contorno. Se il brand ha
      gia' un villain.md aggiornato (`/research-villain`), usa quello prima di
      ricercare da zero.
   f. **Persona e situazioni trigger prima delle scene.** Prima di immaginare una
      storia o una scena leggi buyer persona e situazioni trigger (momento di
      scelta e momento d'uso) nella ricerca e nei file del prodotto. Una scena
      irrealistica il target la riconosce e non compra; test e dettagli nel
      principio 31 di `references/02-writing-principles.md`
      `[dichiarato: Matteo, 2026-12-17]`.

3. **Prima fermata: Matteo sceglie angolo, idea, format e struttura.** Se
   concept, angle e format sono assegnati, verifica la coerenza con mappa e
   guardrail e vai avanti. Se manca l'angolo, l'idea o il format, fermati: non
   scrivere nulla e non scegliere al posto suo, nemmeno se la richiesta dice
   "scegli tu". Prepara in chat la scheda di scelta di
   `references/12-umano-nel-loop.md`, con opzioni gia compilate da angle bank e
   mappa di ricerca (angoli), pain point, hook gia fatti, frasi di recensioni e
   format disponibili, piu' una via libera per una risposta fuori elenco.
   Aspetta la risposta. La presenza di un angolo nella ricerca lo rende una
   proposta, non una decisione strategica già presa da Matteo
   `[dichiarato: Matteo, 2026-12-17]`.
   Se un angolo mostra una zona o un uso che il brand non dichiara, nella scheda
   si segna come opportunità da verificare (`docs/claim-strategy.md`, "Zone e usi
   che il brand non dichiara").
   Per un angolo basato sul problema, dopo la scelta di Matteo, individua il
   pain e il meccanismo che spiega meglio quel pain, tra i candidati della
   ricerca. Usa una causa e
   uno o due passaggi pertinenti, poi indica come il prodotto interviene.
   Se la ricerca non sostiene questa spiegazione, scegli un altro angolo;
   nessuna ad deve essere forzata nella struttura della root cause.
   Quando Matteo segnala che un messaggio o script ha funzionato, registra
   creatività e contesto in `sources/ads-performance/` e
   `brand-context/ads-performance.md`, collega l'angolo e prova lo stesso
   concetto con altro format, apertura, parole o persona. Usa il flusso di
   `references/00-brand-lookup.md`; aggiorna angle bank e learnings secondo
   il tipo di evidenza ricevuta.

4. **Format, struttura e chi parla.** Il format e la struttura li sceglie
   Matteo nella prima fermata quando non li ha dati. Per preparare le opzioni
   usa i 16 format di `references/05-format-selector.md` in base a obiettivo,
   awareness e soprattutto **producibilita'** (regola "Never write
   production-blind" in `references/02-writing-principles.md`). Tu definisci
   voce e persona grammaticale coerenti con format e interprete: brand, founder,
   narratore,
   creator che testimonia davvero o creator che interpreta un cliente. La prima
   persona non e' il default. Il dettaglio completo di ogni format e' in
   `references/formats/<nome-format>.md`. Carica SOLO il file del format scelto,
   non tutti.

**Prima di scrivere hook e body** apri `references/swipe-video/README.md` e
leggi le 2 o 3 schede più vicine per pubblico, momento di vita, consapevolezza e
formato: da lì si prende la mossa, le frasi si scrivono da zero. Apri anche
`references/15-pattern-dai-brief.md`: dice quali scelte sono andate bene o male nei
brief video di Matteo. Consiglia, non vieta `[dichiarato: Matteo, 2026-12-28]`.

5. **Genera i 3 hook e i 2 hook corti** (`_short`, problem o solution aware,
   orientati a prodotto e conversione) con `references/01-hook-system.md`: testo
   on-screen obbligatorio, primi 3 secondi senza pubblicita', ricombinazione hook>body.
   - Scrivi 10 bozze, mostrale in chat e scegline 3 (§2, regola 7): tre idee e
     framework diversi, parlato che si capisce al primo ascolto
     `[dichiarato: Matteo, 2026-12-28]`.
   - Parti da un'ossatura che esiste, con la fonte accanto (ricerca organica,
     mappa, schede vincenti; §6.0a), e la scena non si ferma a meta' per il
     prodotto `[dichiarato: Matteo, 2026-12-28, i passi proposta di Claude]`. Una
     headline statica non si copia nel parlato; ID e stato del claim restano nelle
     note strategiche e la prova si verifica prima di usarla.
   - Fino alla seconda fermata (6b) fissi idea e parlato; testo on-screen, visual e
     gesto producibile dopo il sì di Matteo.
   - Ispirazione: `references/hook-swipe-file.md` per parti, in italiano solo "Come
     usarlo", "Principi psicologici" e la sezione della categoria (`Pet`, `Jewelry`,
     `Fashion`, `Home`, `Beauty`, `Wellness`), mai `General` né i dialoghi in
     inglese (servono solo per gli script in inglese US)
     `[proposta di Claude, ok di Matteo 2026-12-17: variante B]`.

6. **Scrivi il body.** Usa i selling blocks e i principi di scrittura parlata di
   `references/02-writing-principles.md` (per sezioni: l'indice in cima dice quali
   principi leggere sempre), piu' i vincoli di continuita' e ritmo
   di `references/10-parlato-ritmo-e-ponti.md`: ogni blocco tiene il suo
   obiettivo narrativo e la sua prima frase nasce dall'ultima del blocco
   precedente. Distingui sempre **script parlato** da **testo on-screen** (le
   regole sono nel contratto di output). Per la sintassi italiana profonda, i
   selling blocks avanzati e i pattern di scrittura apri l'indice in cima a
   `references/formats-guide.md` (non la guida intera, circa 90 KB): leggi le
   quattro sezioni segnate "sempre" e, delle altre, solo quelle che servono al
   brief `[proposta di Claude, ok di Matteo 2026-12-17]`.
   Il blocco che presenta il prodotto dice cosa è, come funziona e perché
   funziona, in poche righe. Se il prodotto ha best performer nell'archivio,
   riusa o ritocca i loro blocchi prodotto e "perché funziona": principio 32 di
   `references/02-writing-principles.md` `[dichiarato: Matteo, 2026-12-18]`.

6b. **Seconda fermata: lo script va in chat e Matteo lo approva.** Prima di
   compilare qualsiasi altra cosa mostra in chat solo lo script: i 3 hook e i 2
   hook corti con una riga d'idea ciascuno, il parlato, ID della fonte, poi body
   e CTA. Niente Cosa far vedere, niente Note per Editor, niente testo
   on-screen, niente B-roll, niente file e niente scheda Notion. Prima di
   mostrarlo: lettura ad alta voce, `voice-lint.py` su un file temporaneo,
   controllo fact vs flavor a mano e controllo di realismo di ogni scena. Se lo
   script è completo, lancia anche `sales-reviewer-landi` e mostra il suo report
   sotto la bozza: propone al massimo 3 correzioni, le decide Matteo
   (`references/14-review-esperto-vendita.md`, in BOZZA)
   `[dichiarato: Matteo, 2026-12-22]`. Poi chiedi se lo approva e aspetta un sì
   esplicito: il silenzio non vale come sì. Forma, correzioni e regole sul testo
   dopo l'approvazione: `references/12-umano-nel-loop.md`
   `[dichiarato: Matteo, 2026-12-17]`.

7. **Formatta l'output, solo dopo il sì sullo script.** Applica
   `references/03-output-contract.md` (3 tabelle
   Notion: Hooks, Scene Script, Broll on richiesta). Il parlato approvato resta
   quello: se un gate lo vuole cambiare, mostri a Matteo la riga com'era e com'e' diventata.
   Quando compili una scheda nel database creativo Notion, usa prima il
   template video
   `📽️ 2601_01_specifica`: aspetta che la pagina contenga la testata e i
   database incorporati, poi popola i campi e le righe nei database esistenti.
   Se il template è già presente, riusalo senza applicarlo una seconda volta.
   Se la ricerca ha fornito l'angolo o un hook, conserva la nota interna di
   provenienza prevista dal contratto: ID e fonte devono restare leggibili
   dopo le correzioni del copy, anche nella scheda Notion.
   La procedura completa è nel contratto di output. B-roll: se richiesto, come
   indicazioni semplici per il creator oppure come prompt AI, vedi
   `references/06-broll-generation.md`.

8. **QA prima di consegnare (catena 4 gate).** Vedi
   `references/07-review-gates.md`. In ordine:
   Se hai usato `_creative-translation.md`, verifica prima che ogni ID della
   nota interna esista nella mappa e che la fonte sostenga il passaggio usato.
   0. **Leggi ogni blocco ad alta voce**, una volta sola, senza fermarti
      (`references/10-parlato-ritmo-e-ponti.md` R10). Se ti blocchi su una
      parola, se devi riprendere fiato a meta' frase, se non ti viene naturale
      dirlo, riscrivi prima di far girare i linter. L'esito va nella ricevuta
      Voice come riga `Lettura ad alta voce: eseguita su N blocchi, M riscritti`.
      Per l'italiano, nella stessa lettura applica
      `references/11-italiano-parlato.md`: il linter vede poco di quelle forme.
   0b. `python3 landi-system/scripts/ai-slop-lint.py --tipo video <draft>`
      (nel Brain: `scripts/ai-slop-lint.py`). Controllo comune a ogni testo
      scritto: riscrivi le righe B e R prima dei gate. Non sostituisce
      `voice-lint.py`, che resta il gate sulle regole del parlato.
   a. `python3 scripts/format-lint.py <draft>`. Contratto tabelle. Bounce
      qui ferma la catena.
   b. `python3 scripts/hook-lint.py <draft> .`. Regole hook (3 hook,
      testo on-screen, brand nei primi 3s, diversita').
   c. `python3 scripts/voice-lint.py <draft>`. Tell AI meccanici (evidenza,
      non verdetto).
   d. `python3 scripts/grounding-check.py <draft> .`. Fact vs flavor.
   e. Spawn insieme, in un solo messaggio, `grounding-reviewer-landi` e
      `voice-reviewer-landi` (contesto fresco per ciascuno): non usano l'esito
      l'uno dell'altro e il tempo scende a quello del piu' lento. Se uno dei
      due cambia o rimanda indietro una riga, l'altro rilegge quella riga
      `[proposta di Claude, ok di Matteo 2026-12-17]`.
   f. Agent mancanti:
      Se `grounding-reviewer-landi` o `voice-reviewer-landi` non compaiono tra
      i subagent disponibili nella sessione (il cliente li vede solo se stanno
      in `.claude/agents/` della sua radice), dichiaralo come bounce advisory
      nella ricevuta e non saltare il passo in silenzio (`inferito`).
   g. Se tutti `ships/grounded` → allega 4 receipts (`## Format Review`,
      `## Hook Review`, `## Voice Review`, `## Grounding Review`) in coda al
      brief, consegna.
   h. Se un gate bouncia → rerun mirato solo del gate affetto, torna al
      passo affetto.
   i. **Regola cardinale grounding:** flavor untraced non e' bounce, aggiungi
      label `Tono: illustrativo, non verbatim verificato`.
   j. Lo scoring E-R-C (Emotion, Relevance, Compression) resta parte del
      Voice Review, non ripeterlo separatamente.

---

## I non-negoziabili (valgono sempre, ovunque)

Questi vincono su tutto il resto. Elenco completo, con il testo di ogni regola:
`references/13-non-negoziabili.md` (leggilo prima di scrivere il parlato). Fonte a
monte: `landi-system/docs/anti-ai-slop-writing-standard.md`; i file da riallineare
quando cambia sono in `UPDATE-MAP.md`. In caso di conflitto vale la versione piu'
restrittiva.

- **Mai i tratti tipici dell'AI.** Niente trattino lungo, niente caporali o
  virgolette curve: sempre virgolette doppie dritte ("testo"), anche per il testo
  on-screen.
- **Script = parlato.** Test: "una persona reale direbbe questa frase parlando?".
- **Afferma, non comandare.** Fuori dalla CTA, niente `Smetti di X, inizia a Y`.
- **Niente aforismi nel body** e niente quattro frasi della stessa misura di fila.
- **Lettura ad alta voce obbligatoria**, blocco per blocco; la ricevuta Voice la
  dichiara.
- **Persona del parlato scelta, non preimpostata.** Prima di scrivere definisci chi parla.
- **Script != testo on-screen.** Ogni hook ha il suo testo a schermo, diverso dal
  parlato, in "Note per Editor" con la dicitura "Testo on-screen:".
- **Chiarezza e gerarchia** (`dichiarato: Matteo, 2026-12-29`,
  `landi-system/docs/gerarchia-delle-informazioni.md`). La prima scritta a
  schermo si capisce senza audio. Il finale mette per prima la cosa da fare.
  Le Note per Editor dicono cosa va grande e cosa piccolo. Il gancio puo'
  lasciare una domanda aperta, con parole che si capiscono subito.
- **Producibilita' prima di tutto**, con props quotidiani e brief scannerizzabile.
- **Lo script e' un discorso, non un elenco**: la prima frase di ogni blocco nasce
  dall'ultima del precedente.
- **Storia e scene verosimili per il target**, con fonte nella ricerca o marca
  "proposta, senza fonte nella ricerca" (principio 31).
- **Category entry point, obiezione centrale e primo incontro col prodotto** si
  esplicitano nel parlato (principio 28).
- **Umano nel loop, due fermate.** "Scegli tu" non salta la prima, il silenzio non
  salta la seconda (`references/12-umano-nel-loop.md`).

---

## Se mancano informazioni

Non riempire i vuoti a caso. Fermati e chiedi quando manca uno di questi:
concept, angle, buyer persona di riferimento, format desiderato, dettagli
prodotto/claim, lingua di output, elementi obbligatori vs interpretabili.
Per angolo, idea, format e struttura non si chiede a vuoto: si segue la prima
fermata di `references/12-umano-nel-loop.md`, con opzioni gia compilate.

In modalita `libreria B-roll standard`, concept, angle e format non servono.
Sono invece obbligatori ricerca completata e brand context consolidato.

---

## Controllo qualita'

Enforcement in `references/07-review-gates.md` (catena Format, Hook, Voice,
Grounding, con linter e reviewer indipendenti; lo Stop hook
`.claude/hooks/gate-check.py` segnala i brief senza ricevute). Senza la riga
`Lettura ad alta voce: eseguita su N blocchi, M riscritti` nella ricevuta Voice il
brief non e' consegnabile. Ogni script supera lo scoring E-R-C (Emotion,
Relevance, Compression) del Voice Reviewer e le checklist di
`references/formats-guide.md` sezione 6.2.

---

## Mappa dei reference file

| File | Contiene |
|---|---|
| `references/00-brand-lookup.md` | Come trovare e usare la knowledge di brand, manifest, precedenza prodotto>brand, uso dei verbatim, learnings |
| `references/01-hook-system.md` | Sistema hook completo: layer, tipi, archetipi, open loop, testo on-screen, ricombinazione hook>body |
| `references/02-writing-principles.md` | Scrittura parlata, anti-AI, script vs on-screen, scoring E-R-C, producibilita', concept!=format, verbatim-first |
| `references/03-output-contract.md` | Formato di output tabellare (3 tabelle Notion), colonne, selling block, note editor vs visual creator, override per-format |
| `references/13-non-negoziabili.md` | Testo completo dei non-negoziabili (SKILL.md ne riporta la sintesi) |
| `references/04-bilingual-it-us.md` | Regole italiano nativo + inglese US nativo (keyword, unita', phrasal verb, slang, modali) |
| `references/05-format-selector.md` | I 16 format: quando usarli, obiettivo, chi interpreta, durata, costo, dove approfondire |
| `references/06-broll-generation.md` | B-roll on richiesta: indicazioni semplici per creator oppure prompt AI |
| `references/07-review-gates.md` | **Enforcement**: catena 4 gate (Format/Hook/Voice/Grounding), soglie, lista pattern voice-lint, regola fact-vs-flavor, upgrade advisory→bloccante |
| `references/08-anti-patterns.md` | Galleria degli output sbagliati (AP-01 ... AP-24) con ❌ / ✅ / 🔍. Check finale prima di consegnare e sorgente delle fixture di regressione |
| `references/09-standard-broll-library.md` | Modalita senza concept: libreria B-roll standard permanente del brand |
| `references/10-parlato-ritmo-e-ponti.md` | Continuita' del discorso: fasi narrative e giunture, lista bianca dei ponti, divieto aforismi, alternanza delle lunghezze, struttura del blocco, passivo e nominale, test di lettura ad alta voce |
| `references/formats-guide.md` | Strategia, stile, sintassi italiana, selling blocks avanzati, framework operativo, checklist. Si legge dall'indice in cima, per sezioni. **Non contiene piu' i format** (spostati in `formats/`). |
| `references/formats/*.md` | Un file per format (16 file): Cos'e', Perche' funziona, Come funziona, Struttura, Esempio, Do's & Don'ts. Carica SOLO il file del format scelto. |
| `references/11-italiano-parlato.md` | Italiano che nessuno direbbe a voce: calchi, burocratese, brochure, grammatica da traduzione, riferimenti non introdotti. Per output in italiano, in revisione |
| `references/12-umano-nel-loop.md` | Le due fermate con Matteo: scheda di scelta (angolo, idea, format, struttura) e script in chat da approvare prima di compilare visual, note editor e Notion |
| `references/14-review-esperto-vendita.md` | In BOZZA. Review dell'esperto di vendita sullo script completo, prima della seconda fermata: regole di Stefan Georgi con le fonti, quando gira, cosa consegna |
| `references/15-pattern-dai-brief.md` | Scelte che tornano nei brief video andati bene e in quelli andati male, con i soli conteggi e i limiti del campione |
| `references/swipe-video/README.md` | Annunci video che hanno funzionato, come scheletro: indice, regole d'uso e livelli di prova |
| `references/swipe-video/vincente-01.md`, `vincente-02.md`, `vincente-03.md`, `vincente-04.md` | Le singole schede: carica solo le 2 o 3 più vicine al brief |
| `references/swipe-video/studio-brand.md` | BOZZA. Come si studiano le ads dei brand scelti da Matteo per ricavarne strutture |
| `references/hook-types-library.md` | Libreria dei 20 tipi di hook (preset di apertura) |
| `references/hook-swipe-file.md` | Swipe file hook in inglese (dialogo per format + ~450 formule per categoria/nicchia) + principi psicologici estratti per scrivere hook italiani nativi (non tradotti alla lettera). In italiano si leggono solo "Come usarlo", i principi e la sezione della categoria del prodotto |

Vedi anche `UPDATE-MAP.md` per sapere quale file modificare quando vuoi
aggiornare qualcosa. Per usare la skill su ChatGPT/Gemini, genera il bundle
con lo script `scripts/bundle-skill.sh` dal brain landi-brain.

---

*Skill di Matteo Landi. LinkedIn: https://www.linkedin.com/in/matteolandidigital/*
