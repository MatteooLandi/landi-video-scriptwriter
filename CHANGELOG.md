# Changelog

Tutte le modifiche notabili a questa skill sono registrate qui.

Formato: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versionamento: [Semantic Versioning](https://semver.org/lang/it/).

Regola dei numeri:
- **MAJOR** (1.x.x → 2.0.0) — breaking change nel workflow o nel contratto di output.
  Serve migration.
- **MINOR** (x.1.x → x.2.0) — nuova feature retro-compatibile (nuovo format, nuovo
  linter, nuovo reference).
- **PATCH** (x.x.1 → x.x.2) — bugfix, typo, tuning soglia linter, aggiornamento
  fixture.

---

## [Unreleased]

### Added
- feat(principi): il brief mette per primo cio' che il creator deve girare e dire, con meno informazioni (`dichiarato: Matteo, 2026-12-29`)
- feat(angoli): una zona o un uso che il brand non dichiara si segna come opportunità da verificare (`dichiarato: Matteo, 2026-12-28`)
- feat(brief): nella testata, `Target Audience` è il nome della buyer persona copiato dal file delle buyer persona (`dichiarato: Matteo, 2026-12-28`)
- feat(body): nel "come funziona" del blocco prodotto si nominano gli ingredienti o le parti pertinenti, ognuno con quello che fa (`dichiarato: Matteo, 2026-12-28`)
- feat(hook): se il creator legge il commento di un utente, il brief separa `Legge il commento` da `Parla di sé` e dice il gesto (`dichiarato: Matteo, 2026-12-28`). `hook-lint.py` in questo caso non segnala più il commento a schermo come copia né come troppo lungo (`proposta di Claude`), nuova fixture 10
- feat(hook): sezione 6.0a, prima la struttura e poi le parole. Un momento preciso non si interrompe a metà con il prodotto (`dichiarato: Matteo, 2026-12-28`), con ordine delle fonti e tre test (`proposta di Claude`)
- fix(hook): quando il livello di consapevolezza scende non si aggiunge più una frase ponte se il body si apre già con il passaggio al prodotto (`inferito`, dalla stessa correzione)
- docs(swipe): `swipe-video/studio-brand.md`, come si studiano le ads dei brand scelti da Matteo per ricavarne strutture di hook e di annuncio (`dichiarato: Matteo, 2026-12-28` lo studio, i passi `proposta di Claude`), in BOZZA
- feat(hook): quando si aggiunge un hook a un video che funziona si scrive il livello di consapevolezza di quello vecchio e di quello nuovo, e per scalare se ne prevede uno problem aware o unaware (`dichiarato: Matteo, 2026-12-28`)
- docs(principi): confermato il personaggio scettico in podcast e skit, se dubita per colpa dei prodotti provati prima (`dichiarato: Matteo, 2026-12-28`)
- feat(hook): i 3 hook base cambiano anche framework, cioè la composizione della frase, con il test dell'ossatura (`dichiarato: Matteo, 2026-12-28`, il test è `proposta di Claude`)
- feat(hook): sezione 6.0, i contenuti organici della ricerca si guardano per primi e si possono replicare (`dichiarato: Matteo, 2026-12-28`)
- feat(principi): principio 34, il dubbio cade sugli altri prodotti e mai sul nostro (`dichiarato: Matteo, 2026-12-28`)
- feat(parlato): un numero o una scritta si chiamano con quello che indicano, "la temperatura" (`dichiarato: Matteo, 2026-12-28`)
- feat(pattern): reference nuovo `15-pattern-dai-brief.md`, scelte che tornano nei video andati bene e in quelli andati male, con i soli conteggi (`dichiarato: Matteo, 2026-12-28`)
- feat(hook): il problema si chiama come lo chiama il pubblico, il termine clinico è una variante. Un espediente che ferma lo scroll si segnala e si giudica sul costo per acquisto (`dichiarato: Matteo, 2026-12-28`)
- feat(hook): chi fa un hook. Il creator registra solo un parlato inedito o un visual nuovo, l'editor monta ciò che riusa hook e body (`dichiarato: Matteo, 2026-12-28`). Sostituisce il punto aperto sui due hook corti
- docs(conferme): confermati il 2026-12-28 la fermata con "scegli tu", il testo on-screen dopo il sì, niente PAS e AIDA, le scene contro la ricerca, le cinque sequenze per consapevolezza, la definizione di "conosce il problema", le tre domande del Bridge Educativo, il controllo dell'italiano parlato, l'avviso senza blocco, le quattro mosse, le due regole delle finte call e i quattro format genuini
- feat(vendita): review dell'esperto di vendita sullo script completo, in BOZZA
  - Reference nuovo `14-review-esperto-vendita.md`, con 11 regole di Stefan Georgi e le pagine pubbliche da cui vengono.
  - Agente nuovo `sales-reviewer-landi`, che legge e propone al massimo 3 correzioni senza modificare file.
  - Gira prima della seconda fermata, così Matteo approva il parlato già corretto e i gate lo controllano una volta sola.
  - `[dichiarato: Matteo, 2026-12-22]` l'aggiunta e la prova sul prossimo script completo.
  - `[dichiarato: Matteo, 2026-12-22]` anche il momento in cui gira, i casi in cui si salta e l'obiezione prima della CTA nei video.
  - `[proposta di Claude]` forma del report, controllo sulla durata promessa e sul dato educativo.
- feat(parlato): principio 33 di `02-writing-principles.md`, quello che non è stato detto prima non si dà per noto, e famiglia 5 di `11-italiano-parlato.md` con le sue forme in italiano
  - Copre una cosa o una persona citata prima di presentarla, "il tuo" detto di un figlio e "un'altra marca" senza una marca nominata.
  - Copre anche "uno" col prodotto in mano, un verbo fuori dal suo senso e un vantaggio scontato detto senza il motivo.
  - Le sei correzioni di Matteo stanno nella tabella con data.
  - La prova `evals/italiano-parlato/` ha cinque righe sbagliate e due buone in più.
  - Una riga nuova sta nel test R10, nel Gate 3 e nel reviewer Voice.
  - `[dichiarato: Matteo, 2026-12-21]` le correzioni e "applica miglioramenti alla skill generale".
  - Scriverle come famiglia nuova è `[inferito]`, perché le prime quattro erano già per famiglie.
  - Nel linter non c'è nessuna regola `[proposta di Claude]`, perché un rinvio non presentato non si riconosce con una regex.
- feat(qa): passo 0b della catena, `ai-slop-lint.py --tipo video` del Brain prima
  dei gate. Le costruzioni che `voice-lint.py` vedeva e il linter del Brain no sono
  ora nel linter del Brain (regole `VOI`); le regole del parlato restano qui.
  `[dichiarato: Matteo, 2026-12-21]` che i testi di scrittura vanno controllati,
  collocazione del passo `[proposta di Claude]`.
- feat(scrittura): principio 32, il blocco prodotto dice cosa è, come funziona e
  perché funziona in poche righe; se il prodotto ha best performer nell'archivio,
  i loro blocchi prodotto e "perché funziona" si copiano identici o si ritoccano
  nella forma, soprattutto se stavano a metà video o dopo. `[dichiarato: Matteo,
  2026-12-18]`. Il blocco copiato vale a prescindere dalla consapevolezza del
  pubblico, cambia solo il punto del video in cui arriva `[dichiarato: Matteo,
  2026-12-18]`.
- test(evals): `scripts/check-voice-patterns-sync.py`, confronta la lista pattern di
  `07-review-gates.md` con `voice-lint.py` (vocabolario, espressioni letterali e
  ponti ammessi) e gira dentro `evals/run.py`. `[proposta di Claude, ok di Matteo
  2026-12-17]`.
- feat(workflow): `references/12-umano-nel-loop.md`, due fermate obbligatorie con
  Matteo. Prima fermata: se la richiesta non porta angolo, idea e format, scheda
  di scelta in chat con opzioni precompilate da angle bank, pain, hook fatti,
  recensioni e format, piu' una risposta libera; la struttura si chiede dopo il
  format. Seconda fermata: lo script esce in chat e Matteo lo approva prima di
  Cosa far vedere, Note per Editor, B-roll e Notion. Le due fermate sono
  `[dichiarato: Matteo, 2026-12-17]`; casi limite, forma della bozza, controlli
  prima di mostrarla, blocco del parlato approvato e registro delle scelte sono
  `[proposta di Claude]`.
- feat(writing): principio 31 in `references/02-writing-principles.md`, storia e
  scene verosimili per il target. Prima di scrivere si leggono ricerca, buyer
  persona e situazioni trigger; ogni scena passa un test e ha una fonte o la
  marca "proposta, senza fonte nella ricerca". La regola e' `[dichiarato:
  Matteo, 2026-12-17]`; test, elenco delle scene irrealistiche, esito bounce o
  warning nel Gate 4, caso dei format comici e passaggio dalla scheda di scelta
  sono `[proposta di Claude]`. Richiamata in `SKILL.md` (passo 2f, controllo del
  passo 6b, non-negoziabile), `AGENTS.md`, `12-umano-nel-loop.md`,
  `03-output-contract.md`, `06-broll-generation.md` e `07-review-gates.md`.
- feat(swipe): `references/swipe-video/vincente-04.md`, scheletro del
  complimento invidiato (`dichiarato: Matteo, 2026-12-08: "ok per gli
  scheletri"`).
- feat(writing): principio 30, meccanismo con causa e poi azione, test angolo o
  meccanismo, punto debole delle alternative dalle recensioni negative
  (`dichiarato: Matteo, 2026-12-10`). Blocco "Unique Mechanism" e "Bridge
  Educativo" in `formats-guide.md` allineati. Esempio della crema, dal problema
  alla CTA, al posto di quello dell'app `[proposta di Claude, approvata da Matteo
  il 2026-12-10]`.

### Changed
- docs(brief): le note per l'editor indicano le clip o i testi da aggiungere,
  gli split screen e i B-roll adatti al format, e i link a clip gia' presenti
  nel Drive del brand. La cella resta vuota quando basta il girato del creator.
  `[dichiarato: Matteo, 2026-12-18]`.
- docs(voice): le tre proposte del 2026-11-20 riviste con Matteo il 2026-12-17
  (`dichiarato: Matteo, 2026-12-17`). (1) Passaggio performer del gate Voice
  tenuto, con rimando a `11-italiano-parlato.md` per i calchi. (2) R8 su modali
  impilati e perifrasi causative: warning solo sopra i 90 secondi e non nei format
  dove conta la genuinita', come lo yapper; format genuini oltre lo yapper e tetto
  di lunghezza da definire con Matteo. (3) Alternativa a/b nella cella: da rifiuto
  del gate Voice a warning; nello script resta una sola versione, la sceglie
  Matteo sulla bozza in chat, e l'alternativa si propone solo se cambia il target
  (esempio: "mio marito" e "mia moglie"). La forma warning e' `inferito` e i
  linter restano com'erano.
- perf(hook): `hook-swipe-file.md` si legge per parti. Per uno script in italiano si
  aprono "Come usarlo", i principi e la sezione della categoria del prodotto (`Pet`,
  `Jewelry`, `Fashion`, `Home`, `Beauty`, `Wellness`), non `General` ne' i dialoghi
  in inglese; il file non perde testo. Istruzione aggiunta in `SKILL.md` passo 5,
  `AGENTS.md`, `01-hook-system.md` e nel file stesso. [proposta di Claude, ok di Matteo 2026-12-17: variante B].
  La prova prima/dopo su due brief non e' ancora stata fatta.
- perf(guida): `references/formats-guide.md` ha un indice in cima, con le quattro
  sezioni da leggere sempre (2.8, 3.6, 5.5, 6.2) e le altre per compito; il passo 6
  di `SKILL.md` e `AGENTS.md` rimandano all'indice invece delle Parti 2, 3 e 5
  intere, senza togliere testo; nella guida ho corretto due titoli vuoti e un secondo
  "6.2", ora 6.5. La prova su due brief, con la guida letta intera e per sezioni, non e' ancora stata fatta.
  `[proposta di Claude, ok di Matteo 2026-12-17]`.
- perf(gate): i reviewer Voice e Grounding partono insieme (passo 8 di `SKILL.md`,
  `AGENTS.md`, `07-review-gates.md`); se uno cambia una riga, l'altro la rilegge.
  `[proposta di Claude, ok di Matteo 2026-12-17]`.
- fix(voice-lint): tre differenze rispetto alla lista del documento: `offre
  un'esperienza` e `aggiungilo al tuo itinerario` ora fanno scattare il pattern,
  `esclusivo` e le sue forme entrano nel vocabolario; nel documento `one more
  look` diventa `take one more look`. `[proposta di Claude, ok di Matteo
  2026-12-17]`.
- feat(workflow): il passo 3 di `SKILL.md` non sceglie piu' l'angolo quando la
  scelta e' delegata: "scegli tu" non salta la prima fermata, si prepara la
  scheda con un consiglio e si aspetta il sì. Passo 6b nuovo (script in chat) e
  passo 7 che parte dopo il sì. Sostituisce la regola che con la scelta delegata
  faceva procedere da soli. `[proposta di Claude]` su richiesta di Matteo del
  2026-12-17.
- docs(brief): nella cella "Cosa far vedere" una clip silenziosa da registrare a
  parte si segna `Clip a parte:` (prima `B-roll separato:`), un gesto durante il
  parlato non porta etichetta. Le indicazioni al creator sono brevi e dicono
  l'azione, senza ripetere "il creator fa" (`dichiarato: Matteo, 2026-12-17`).
- feat(review): il reviewer Voice legge anche `10-parlato-ritmo-e-ponti.md` e il
  nuovo `11-italiano-parlato.md` (calchi, burocratese, brochure, grammatica da
  traduzione), con una passata apposta sull'italiano. Richiesta `[dichiarato:
  Matteo, 2026-12-02]`; elenco ed esempi `[proposta di Claude]`.
- docs(agents): i due reviewer dicono dove stanno i file nel Brain e nel cliente.
- test(evals): prova fissa `evals/italiano-parlato/` per misurare quante frasi
  sbagliate becca il reviewer e quante buone segnala per errore. `[proposta di
  Claude]`
- docs(AGENTS): la lettura delle schede `swipe-video/` entra anche nel workflow di
  Codex.
- feat(swipe-video): libreria di annunci video che hanno funzionato, salvati come
  scheletro con `[prodotto]` al posto di marca e categoria, senza numeri. La
  skill legge le schede vicine prima di scrivere. Scheletro nel Brain
  `[dichiarato: Matteo, 2026-12-02]`; forma delle schede e livelli di prova
  `[proposta di Claude]`.
- docs(writing-principles): principio 29, quattro mosse che tornano nei testi di
  Matteo (dipendenza che sparisce, scagionare, identità in chiusura, paura detta
  come la si pensa). `[inferito]`
- docs(hook-system): footage pensato apposta nei primi 2 o 3 hook; negli hook
  aggiunti in editing si ricombina il girato. Corregge la regola che vietava clip
  in più per ogni variante. `[dichiarato: Matteo, 2026-12-02]`. Resta da definire
  come si producono i due hook corti.
- docs(writing-principles): principio 28, l'obiezione decisiva va nello script e il
  prodotto si spiega da zero (test del primo incontro, test del carico di lavoro),
  con le righe collegate in `07-review-gates.md`, `SKILL.md` e `AGENTS.md`.
  `[dichiarato: Matteo, 2026-11-14]`
- docs(output-contract): procedura per compilare le schede Notion con il template
  video e props comuni per prove visive e metafore. Le due regole sono
  `[dichiarato: Matteo, 2026-11-14]`. Il naming `V1`/`V2` della stessa data non
  entra: vale `HookN_etichetta` del 2026-11-20.
- docs(hook-system): l'awareness si classifica dall'apertura e non dal prodotto che
  compare nel finale; due hook cambiano l'idea d'ingresso e non solo il look.
  Il paragrafo sull'awareness arriva senza marca di provenienza: da confermare con
  Matteo.
- feat(hook-system): la consegna ha 3 hook base + 2 hook corti. Prima erano 3 hook
  (piu' righe di ricombinazione per l'editor, senza parlato nuovo). Adesso, in
  piu', ci sono `Hook4_solutionAware_short` e `Hook5_problemAware_short`: due hook
  con parlato e testo on-screen propri, per versioni brevi dell'ad e orientati a
  prodotto e conversione. `hook-lint.py` avvisa (warning, non blocca) se i `_short`
  sono meno di 2. `[dichiarato: Matteo, 2026-12-02]`: "proponi ogni volta almeno 3
  hook come fai già e altri 2 più per versioni brevi/più orientate a prodotto e
  conversione". Nomi `Hook4_solutionAware_short` e `Hook5_problemAware_short`
  `[dichiarato: Matteo, 2026-12-02: "va bene"]`; l'avviso del lint `[proposta di
  Claude]`.
- docs(hook-system): eccezione in sez. 5 "la categoria in mano, nella situazione
  d'uso". Prima il divieto dei primi 3 secondi bloccava ogni hook che mostra il
  prodotto. Adesso gli hook corti problem o solution aware possono mostrare la
  categoria in mano e dire per cosa la usi ("questa la uso per [azione] quando sono
  in giro"). Gli hook unaware e le ad lunghe restano sotto il divieto. Restano
  vietati brand, nomi di prodotto del `_manifest.md`, prezzo, offerta e
  caratteristiche, salvo specifiche richieste di Matteo. `[dichiarato: Matteo,
  2026-12-02]` sia per il perimetro ("in contesti in cui facciamo hook problem
  aware o solution aware e facciamo un'ad piu' corta che parla prima del
  prodotto") sia per i divieti ("esatto, ovviamente salvo specifiche richieste da
  parte mia").
- docs(hook-system): le varianti video si differenziano nel visual con lo stesso
  footage di riferimento, senza chiedere clip in piu' al creator (inquadratura,
  punto di partenza, ordine, testo a schermo, B-roll). `[dichiarato: Matteo,
  2026-12-02]`; gli esempi sono `[proposta di Claude]`.
- docs(output-contract): quattro righe per il creator accanto alle indicazioni di
  registrazione raw: `Cosa registrare e come` (Step 1 parlato con luce e audio
  puliti e prodotto in mano, Step 2 scene mute col nome del modulo), `Luoghi`,
  `Per gli hook` (fino a quale hook registrare) e `Se una scena non si puo'
  girare`. Righe corte, scritte da persona, mai blocchi lunghi. `[dichiarato:
  Matteo, 2026-12-02]` ("ok" e la regola sul testo); base delle righe `[inferito]`,
  la testata dei brief 2025.
- docs(output-contract): 14 tag Selling Block dei Notion di Matteo aggiunti alla
  libreria (Educate, Explanation, Desired Outcome, Social proof, Authority,
  Testimonial, Humor, intrigue, Small Blemish, Reduce perceived Cost, Urgency,
  Scarcity, Offer, Guarantee) e nota sugli alias `Agitate` e `Product/Solution`.
  I nomi sono `[verificato]` sullo schema Notion, le definizioni sono
  `[proposta di Claude, 2026-12-02]`, accettate da Matteo (`[dichiarato:
  2026-12-02]`, "ok"). `format-lint.py` li accetta; corretto anche
  il falso avviso su `Bridge / Discovery`, che il lint spezzava sullo slash.
- feat(voice-lint): il controllo di documento "ponte mancante" riconosce anche
  `Invece`, `Adesso` e `Ora` come apertura che collega i blocchi (prima solo E, Ma,
  Perche', Quindi, Poi, Allora e i ponti della lista bianca). `Inoltre` resta fuori
  (AP-10). Fixture invariate, eval 21/21. `[dichiarato: Matteo, 2026-12-02]`
  ("ci sta"), base: i moduli dei brief 2025 di Matteo aprono spesso cosi.
- feat(format-lint): `Hook1_proprietarioStanco` e' la forma preferibile del Module.
  `Hook 1` senza etichetta resta accettato e `format-lint.py` lo segnala con un
  avviso. `Hook 1 - proprietario stanco`, con etichetta e spazi, non e' piu'
  accettato. Fixture `07` aggiornata, nuova fixture `09` che si aspetta il rifiuto.
  `[dichiarato: Matteo, 2026-11-20]`; l'avviso come modo di dire "non preferibile"
  e' `[inferito]`.
- feat(output-contract): il Module dell'hook si scrive senza spazi, con l'etichetta
  in camelCase che dice il criterio del brief: `Hook1_proprietarioStanco` per i
  cluster di pubblico, `Hook1_problemAware` per i livelli di consapevolezza.
  `format-lint.py` accetta la forma nuova (`Hook1_` seguito da una sola parola,
  senza spazi). Fixture
  `08-etichette-hook-consapevolezza.md`. Eval 19/19.
  `[dichiarato: Matteo, 2026-11-20]` per la forma e i due criteri;
  `[inferito]` per la compatibilita' con la forma vecchia.
- feat(output-contract): la versione corta di un hook usa lo stesso nome con
  `_short` in fondo, `Hook1_problemAware_short`, e `short` e' sempre l'ultima
  aggiunta (`Hook1_problemAware_short (per editor)` se e' anche solo per l'editor).
  `format-lint.py` e `hook-lint.py` accettano la forma e non la contano tra i tre
  hook base. Sostituisce `Hook N short`, che i linter rifiutavano.
  `[dichiarato: Matteo, 2026-11-20]`
- feat(output-contract): la riga solo per l'editor si scrive col nome del hook con
  underscore e `(per editor)` tra parentesi, `Hook4_problemAware (per editor)`. Il
  nome prima della parentesi e' quello che l'editor usa per i file (nome del brief
  piu' nome della variante, tutto con underscore). `format-lint.py` e
  `hook-lint.py` accettano la forma nuova e la vecchia `Hook 4 (per editor)`.
  Matteo ha scartato la proposta `Hook1_short` e `Hook4_perEditor`.
  Ogni riga di montaggio ha un numero nuovo (nome del file unico) e l'etichetta del
  hook da cui parte, scelta da Matteo tra due alternative.
  `[dichiarato: Matteo, 2026-11-20]`
- docs(output-contract): celle di `Cosa far vedere`, `Note per Editor` e props brevi
  e schematiche, a capo dopo ogni frase, e comprensibili a tutti anche da chi
  legge in fretta (soggetto e oggetto espliciti, si taglia il superfluo e mai il
  significato). `[dichiarato: Matteo, 2026-11-20]`
- docs(output-contract): la regola dei due ruoli (nessuna ripresa del creator in
  `Note per Editor`) passa da `inferito` a `dichiarato`, confermata da Matteo.
  `[dichiarato: Matteo, 2026-11-20]`
- docs(output-contract): una azione per riga nelle celle e nei props; frasi che
  spiegano il perche' senza istruire si eliminano; pause e gesti di chi recita in
  `Cosa far vedere`; immagine di esempio nei props con lavagna o fogli. `AP-02`
  esteso al testo on-screen; scala del pubblico qualitativa o in un esempio condizionale nel parlato
  e prodotto introdotto prima di nominarlo, soglie flessibili nella CTA
  (`02-writing-principles.md`). `[dichiarato: Matteo, 2026-11-19]`
- feat(hook-lint): warning se due hook base hanno lo stesso testo on-screen
  (`AP-02`, Gate 2). `[dichiarato: Matteo, 2026-11-19]`
- docs(writing-principles): nelle finte call l'on-screen dell'hook parla la
  lingua di chi guarda, il ruolo del target compare anche nei dialoghi, stesso
  pronome verso l'altro personaggio in tutti gli hook, `a te` e `da solo` solo
  con team e soglia, si dice in chiaro cosa manca. `[inferito: correzioni di
  Matteo, 2026-11-19]`

### Fixed
- fix(format-lint): il Module dell'hook ammette l'etichetta descrittiva prevista
  da `03-output-contract.md` (`Hook 1 - proprietario stanco`). Prima ogni
  etichetta era un finding. `[inferito: proposta cliente 2026-09-30]` Sostituito il
  2026-11-20: quella forma con spazi non e' piu' accettata, vedi sotto.
- fix(hook-lint): il testo on-screen finisce alla prima riga o al primo `<br>`,
  quindi le istruzioni che seguono nella stessa cella non fanno scattare il
  limite di 14 parole. `[inferito: proposta cliente 2026-09-30]`
- fix(hook-lint): le righe `Override: hook: <motivo>` descritte in
  `07-review-gates.md` vengono lette: i finding del gate hook restano visibili
  come warning con il motivo. `[inferito: proposta cliente 2026-09-30]`
- fix(grounding-check): non conta come fonte un numero che compare solo in righe
  o blocchi di divieto ("non riusare", "senza fonte"), e un numero con
  separatore delle migliaia (`20.000`) e' un solo fatto, non due frammenti.
  `[inferito: proposta cliente 2026-09-30]`
- test: fixture `07-contratto-linter-allineati.md`. Eval 17/17.

### Changed
- docs(output-contract): regola vincolante dei due ruoli anche in senso inverso,
  nessuna ripresa del creator (luce, gesto, inquadratura, setting) in
  `Note per Editor`. `[inferito: proposta cliente 2026-10-22]`
- docs(skill): il passo QA e/f dichiara come advisory un reviewer non
  raggiungibile dal cliente, invece di saltarlo in silenzio.
  `[inferito: proposta cliente 2026-09-18]`

### Added
- feat(writing): principio 27, tre punti ora `dichiarato` dalle spiegazioni di
  Matteo: persone reali e non oggetti personificati (nel Fake Call, un gestore che
  assume e un candidato che arriva da un altro hotel), il "them" ha una ragione
  perche' non vuole sembrare incompetente (giro di parole, chiarezza, vergogna), il
  soggetto e' il cambiamento (`Resta uguale`). La variante intervista di
  `references/formats/13-us-vs-them.md` parla di persone reali.
  `[dichiarato: Matteo, 2026-11-14]`
- feat(writing): principio 27, quattro regole in piu' dalle risposte che Matteo
  ha riscritto in un brief Fake Call: il "them" ha una ragione o un
  comportamento reale invece di un esito o di una gag, un registro per
  personaggio, l'intervistatore reagisce e l'intervistato spiega, le note per
  l'editor si riallineano alle battute cambiate. Il blocco 3 della variante
  intervista di `references/formats/13-us-vs-them.md` rimanda al principio.
  `[inferito: modifiche di Matteo a un brief Fake Call, 2026-11-14]`
- feat(writing): principio 27 in `references/02-writing-principles.md`, il
  personaggio parla come uno del settore: voce ed emozione, lessico del target,
  tu e voi, prodotto dopo una reazione umana, concreto al posto dello slogan
  (anche on-screen). Nel principio 10, CTA a basso attrito ("senza impegno") solo
  se il brand lo conferma. `[inferito: modifiche di Matteo alle battute di un
  brief Us vs Them, 2026-11-14]`
- feat(output-contract): scritte fisse e avvisi una volta sola nella testata,
  tag di target compatto (`HOTEL DA 10+ CAMERE`), importi di esempio plausibili.
  `[inferito: modifiche di Matteo a un brief Us vs Them, 2026-11-14]`
- feat(output-contract): testata del brief corta e ordinata, formattazione
  standard delle celle Notion (etichette di chi parla in grassetto, corsivo per
  alternative e gesti, trattino nelle celle vuote, varianti `Hook N short` e
  `Hook N (per editor)`, arancione solo per cio' che si consegna) e numeri
  adattabili (parentesi quadre, relazione da rispettare, nessun numero
  sostituibile nel parlato registrato una sola volta). Nascono dalla pagina di un
  brief Us vs Them che Matteo ha accorciato e riformattato a mano.
  `[dichiarato: Matteo, 2026-11-14]` per testata e numeri;
  `[inferito: modifiche di Matteo alla pagina del brief, 2026-11-14]` per la
  formattazione delle celle.
- feat(writing): principio 26 in `references/02-writing-principles.md`, la
  risposta risponde alla domanda (causa, conseguenza, azione), il referente e'
  esplicito, le parole che calibrano ("solo", "quando serve") restano. Nasce da
  una risposta di un brief che rimandava al ruolo invece di spiegare il perche'.
  `[dichiarato: Matteo, 2026-11-14]`
- feat(formats): variante "intervista a due voci in split-screen" in
  `references/formats/10-street-interviews.md` e variante "Us vs Them in forma di
  intervista" in `references/formats/13-us-vs-them.md`, con voce fuori campo e
  domande scritte a schermo. `[dichiarato: Matteo, 2026-11-13]`,
  `[verificato: fotogrammi del video di riferimento, 2026-11-13]`
- feat(hooks): `references/01-hook-system.md` §8a, l'hook a domanda porta la
  domanda esplicita e il body riparte dalla risposta; §8b, "hook short" che parte
  dal body con testo applicato al posto dell'intro. `[dichiarato: Matteo,
  2026-11-13]`
- feat(claims): principio 25 in `references/02-writing-principles.md`, promesse
  di scopo e voce di categoria. Cio' per cui il prodotto e' nato si scrive senza
  prova riga per riga; un'affermazione che il prodotto non prova da solo puo'
  avere la categoria o il meccanismo come soggetto, con la cifra che resta con la
  sua fonte. Il Gate 4 (`references/07-review-gates.md`) e l'agente
  `grounding-reviewer-landi` distinguono ora la promessa di scopo dai fact:
  la prima non fa bounce, i bounce restano per feature con nome proprio,
  integrazioni, piani, prezzi e condizioni di contratto non tracciati. Il metodo
  completo sta in `docs/claim-strategy.md` del Brain. Nasce da un video pubblico
  di un brand di software per hotel che dice la cifra senza nominare il prodotto.
  `[dichiarato: Matteo, 2026-11-13]`
- feat(formats): Struttura 4 dell'Educational VSL, "3 segni → non è normale →
  vera causa → prodotto", con foglio di compilazione a 4 passi, in
  `references/formats/04-educational-vsl.md`. La struttura non dipende dal
  format. Viene da un'analisi pubblica di un'agenzia e da un ad guardato a
  fotogrammi. `[dichiarato: Matteo, 2026-11-12]`
- feat(output): pattern per l'editor "overlay stack" (una prova visiva per
  frase, cambio di inquadratura a ogni sezione, prodotto a tutto schermo,
  sottotitoli a 1-3 parole) in `references/03-output-contract.md`, sezione Note
  per Editor. `[dichiarato: Matteo, 2026-11-12]`
- feat(formats): bozze dei format 15 `AI Animation` e 16 `Song Ads` in
  `references/formats/`, con righe in `05-format-selector.md` e conteggio dei
  format portato a 16 in `SKILL.md` e `formats-guide.md`. Nomi provvisori. I
  campi non definiti sono marcati `da definire con Matteo`. Nessun video dei
  due format è stato guardato, tranne lo script parlato dell'ad per il format 15.
  `[dichiarato: Matteo, 2026-11-12]`
- feat(formats): nuovo format 14 `Yapper Ad` in `references/formats/14-yapper-ad.md`,
  con riga in `05-format-selector.md` e conteggio dei format portato a 14 in
  `SKILL.md` e `formats-guide.md`. Nome e autonomia dal format Story UGC sono di
  Matteo `[dichiarato: Matteo, 2026-10-14]`. Struttura e regia vengono da una
  guida pubblica di agenzia; i campi non definiti da Matteo sono marcati
  `da definire con Matteo` (quando si sceglie, durata, costo, tag cronologia,
  esempio).
- feat(voice): nuova regola sulla persona del parlato. Prima di scrivere si
  definisce chi parla in base a format e interprete: brand, founder, narratore,
  creator che testimonia davvero o creator che interpreta un cliente. La prima
  persona non e' piu' il default, ma una scelta coerente con il ruolo. Le
  esperienze inventate non possono essere presentate come recensioni reali.
  Allineati `SKILL.md`, `AGENTS.md`, `references/02-writing-principles.md` §1.1
  e `UPDATE-MAP.md`. `[dichiarato: Matteo, 2026-10-08]`
- feat(parlato): nuovo `references/10-parlato-ritmo-e-ponti.md`, il file della
  continuita' del discorso. Dieci regole: la domanda unica prima di ogni blocco,
  fasi narrative con giunture che non si sentono, lista bianca dei ponti ammessi,
  divieto di aforismi nel body, alternanza delle lunghezze, struttura interna del
  blocco, frammento singolo libero, passivo e nominale fuori dal parlato, termini
  tecnici sempre spiegati, test di lettura ad alta voce.
  `[dichiarato: Matteo, 2026-09-25]`
- feat(parlato): lista bianca dei ponti (`Senti,`, `Guarda,`, `E sai qual e' il
  punto?`, `E li' e' dove cambia tutto.` e le altre 12) esente dai pattern
  `signposted transition` e `rhetorical self-question`, in
  `07-review-gates.md` e in `scripts/voice-lint.py`.
- feat(parlato): sei non-negoziabili nuovi in `SKILL.md` e `AGENTS.md` (discorso
  non elenco, niente aforismi, ritmo alternato, passivo fuori dal parlato,
  lettura ad alta voce obbligatoria, soglia dei frammenti a tre di fila).
- feat(parlato): il test di lettura ad alta voce diventa il passo 0 del QA e
  lascia la riga `Lettura ad alta voce: eseguita su N blocchi, M riscritti` nella
  ricevuta Voice. Senza quella riga il brief non e' consegnabile.
- feat(output-contract): tag Selling Block `Villain` nel gruppo apertura, per la
  fase del nemico comune che il workflow usava senza avere un tag.
- feat(anti-patterns): AP-21 (aforisma nel body), AP-22 (blocchi corretti ma
  scollegati), AP-23 (passivo e nominalizzazione), AP-24 (ritmo piatto).
- feat(voice-lint): quattro check nuovi come warning che non contano nella
  density e non bloccano: aforisma per eco, ritmo piatto, passivo e
  nominalizzazione, ponte mancante tra i blocchi (check di documento).
- test: fixture `06-ponti-ritmo-clean.md`, i ponti della lista bianca e il
  frammento singolo devono restare puliti. Eval 15/15.

### Changed
- `references/02-writing-principles.md` principio 23: maiuscole di enfasi ammesse
  nel parlato su parole intere dette con urlo o molta enfasi, seguite da `!` o da
  `?` legato a uno shock. Riallineati `AGENTS.md`, `07-review-gates.md` e
  `.claude/agents/voice-reviewer-landi.md`. `[dichiarato: Matteo, 2026-10-14]`
- `references/10-parlato-ritmo-e-ponti.md` R3: scopo dei connettori (parlato piu'
  vero, lavoro piu' semplice per chi recita) e criterio caso per caso in base al
  tono del format. Nel dialogo il collegamento e' la risposta all'altro.
  `[dichiarato: Matteo, 2026-10-14]`
- gate Hook (`07-review-gates.md`, `scripts/hook-lint.py`): il warning sulle
  prime parole di throat-clearing vale per hook da narratore ed educational. Il
  linter legge il format dalla riga `Format:`. `[dichiarato: Matteo, 2026-10-14]`
- `scripts/voice-lint.py`: il check "ponte mancante" salta i dialoghi, dove
  la maggior parte dei blocchi apre con l'etichetta di chi parla.
- `references/formats/06-podcast-ads.md`: sezione "Podcast fake animato:
  personaggi che fanno accadere la storia" (ruoli, struttura, psicologia del
  target) e "Voce dei personaggi" (appellativi dei personaggi bambino).
  `references/03-output-contract.md`: indicazioni visive senza prefisso
  `Camera:`. Regole dell'8 ottobre 2026 prima presenti solo in una copia
  locale della skill.
- `references/02-writing-principles.md` principio 24 "L'emozione si vede nella
  scena": il pain emotivo emerge da una microazione, dalla reazione di chi sta
  intorno e da un payoff, senza limitarsi a nominare l'emozione; con bambini,
  oggetti o altri personaggi fittizi la loro osservazione fa da specchio comico,
  senza affermare effetti sullo sviluppo. Rinvia a
  `references/formats/06-podcast-ads.md`. Regola dell'8 ottobre 2026, prima
  presente solo in una copia locale della skill in un progetto cliente; chi l'ha
  dichiarata non e' registrato `[sconosciuto]`.
- `references/02-writing-principles.md` principio 21: la soglia del vincolo di
  montaggio passa dal frammento singolo alla serie da tre di fila.
- `references/formats-guide.md`: rimossi i 31 trattini lunghi dal corpo del file
  (restano le due righe in cui il trattino e' l'oggetto del discorso), riscritti
  gli esempi che insegnavano ponti vietati (`Ecco la verita':`) e triplette
  bilanciate (`e' efficace, e' sicuro, e' garantito`).
- `SKILL.md`: `references/08-anti-patterns.md` era assente dalla mappa dei
  reference file, quindi una sessione che si fidava della mappa non lo apriva mai.
- feat(voice): collegamento esplicito allo standard anti AI-slop del Brain
  (`landi-system/docs/anti-ai-slop-writing-standard.md`) in `SKILL.md`,
  `AGENTS.md`, `02-writing-principles.md` e `UPDATE-MAP.md`, cosi' un
  aggiornamento dello standard sa quali file toccare qui.
- feat(voice): principi 20-23 in `02-writing-principles.md`: afferma invece di
  comandare, frammenti validi solo se il montaggio li regge, varieta' degli
  attacchi di frase nel body, enfasi come marca di delivery nelle Note per
  Editor con obbligo delle due versioni finche' Matteo non fissa la linea.
- feat(voice): anti-pattern AP-17 (comando), AP-18 (frammenti senza montaggio),
  AP-19 (falso contrasto completo), AP-20 (numeri di risultato nudi).
- feat(voice-lint): pattern `false contrast` e `command scaffold`, con voci nel
  Gate 3 di `07-review-gates.md`. Frammenti, attacchi ed enfasi restano al
  reviewer.
- test: fixture `05-command-contrast-slop.md` (9 flag attesi, CTA, istruzione
  d'uso e obiezione nominata restano pulite). Eval 14/14.
- feat(formats): unify Podcast Reale/Fake into single format
- feat(hooks): `01-hook-system.md` §4, nuova sezione "Come scrivere il testo
  on-screen" (da una revisione manuale verificata indipendentemente): nomina
  l'oggetto concreto non il meccanismo tecnico, formula causa-effetto per
  overlay legati a un oggetto specifico, ancora tematica prima di ogni
  domanda retorica, stesso lessico verbatim del parlato, coerenza tra
  overlay dell'hook e scena Body a cui si aggancia quando annotato con
  punto di ingresso (§8a/8b).
- feat(hooks): nuovo `references/hook-swipe-file.md`, swipe file hook in
  inglese (dialogo per format Podcast/Street Interview/Skit/POV/Organic +
  ~450 formule per categoria General/Pet/Jewelry/Fashion/Home/Beauty/
  Wellness), con sintesi dei meccanismi psicologici sottostanti per scrivere
  hook italiani nativi (non tradotti alla lettera). Aggiunte 3 tecniche
  nuove in `01-hook-system.md` §4: filtro esplicito come hook intero,
  target del regalo (buyer diverso da chi usa), GRWM come veicolo per la
  curiosita'. Mappa reference aggiornata in `SKILL.md` e `AGENTS.md`.
- feat(dialogue): tecniche avanzate per dialoghi a botta e risposta in
  `formats-guide.md` §5.7 (avversativa in apertura turno, claim specifico vs
  lessico di personaggio, nota di delivery per imperfezioni fonetiche, tag
  retorico per format comici, coerenza lessico/meccanismo reale, cambio di
  persona segnalato nel visual, dettagli anagrafici/numerici verificati,
  completezza dei pronomi nel parlato); regola di continuita' multi-speaker
  hook to body in `01-hook-system.md` §8a; principi 18-19 in
  `02-writing-principles.md` (lessico preciso come voce di personaggio,
  delivery note per imperfezioni scritte foneticamente)

### Changed
- Gate Grounding: i numeri/percentuali senza fonte attivano il **claim flag**
  (scrive versione sicura + aggressiva + eventuale versione come testimonianza,
  scelta all'utente) invece del bounce silenzioso. Categorie regolate flaggate
  sempre, nessuno stop duro. Vedi `docs/claim-strategy.md` del Brain.
- Il Voice gate ora include test del neofita, category entry point esplicito,
  impalcatura generica, specificita' apparente e residui conversazionali.
- La transcreation IT/US deve reggere senza l'originale e usare lessico di
  categoria nativo, non limitarsi alla correttezza grammaticale.
- Il trattino lungo resta sempre vietato. Il trattino medio e' vietato come
  punteggiatura, ma ammesso in intervalli e coppie reali.

### Fixed
- —

---

- feat(voice): tre punti da proposte di un progetto cliente del 2026-10-13, approvati da
  Matteo il 2026-11-20 (`dichiarato`, formulazione `inferito`). (1) Passaggio performer nel
  gate Voice di `07-review-gates.md`: ogni battuta riletta con la lente di chi la recita,
  riga di ricevuta `Passaggio performer: eseguito su N battute, M riscritte`. (2) R8 di
  `10-parlato-ritmo-e-ponti.md` esteso a modali impilati e perifrasi causative, warning del
  reviewer, con richiamo in AP-23. (3) Alternativa a/b lasciata nella cella del parlato:
  bounce del gate Voice. Nessuna modifica ai linter. La domanda di intake sulla voce dei
  personaggi esisteva gia' per i podcast animati in `formats/06-podcast-ads.md`.

## [1.2.0] — 2026-08-27

### Added
- **`references/02-writing-principles.md` §11-14** — quattro principi nuovi:
  - §11 Concretezza prima delle astrazioni: nomina gesto/oggetto/risultato osservabile invece di "esperienza", "trasformazione", "soluzione".
  - §12 Chiarezza prima dell'eleganza: frasi semplici, una idea per volta, non dimostrare bravura.
  - §13 Quota controllata di imperfezione: ripetizioni, frammenti, "quindi"/"cioe'"/"ok" deliberati rendono il parlato credibile; grammatica troppo uniforme e' segnale AI.
  - §14 Testo pulito ma generico e' comunque un fallimento: linter misura density AI, non certifica voce; serve piu' corpus verbatim.

---

## [1.1.0] — 2026-08-22

### Added
- Sezione **"Quando NON usare questa skill"** in `SKILL.md` — anti-trigger espliciti
  per evitare attivazione su blog post, copy statici, email, landing SEO, script
  >90s, lingue diverse da IT/US-EN, post-production, media planning. Include
  edge case (attiva con warning).
- **`references/08-anti-patterns.md`** — galleria di 12 anti-pattern (em-dash, hook
  simili, numeri inventati, brand-name-3s, on-screen literal, AI voice tells,
  puffery, CTA generica, founder senza founder, testo scritto vs parlato, verbatim
  come slogan, format sbagliato). Ogni voce con `❌ / ✅ / 🔍`.
- **`.github/workflows/evals.yml`** — CI GitHub Actions che lancia `evals/run.py` a
  ogni push/PR sui path skill-critici (scripts, fixtures, evals, references,
  SKILL.md).
- **`CHANGELOG.md`** — questo file, con SemVer.
- **`CONTRIBUTING.md`** — guida per contributor futuri (branching, commit style,
  evals pre-push, come aggiungere reference/format/fixture/anti-pattern/linter).

### Changed
- `README.md` — rimossi riferimenti a `PORTABLE-master-prompt.md` e
  `PORTABLE-BUNDLE.md` (deprecati), aggiunta sezione "Bundle per LLM esterni" che
  rimanda a `bundle-skill.sh` nel brain, aggiunte referenze a CHANGELOG e
  CONTRIBUTING.

---

## [1.0.1] — 2026-08-21

### Changed
- Split di `references/formats-guide.md` (5632 → 2844 righe). La Parte 4 (dettaglio
  format) e' stata spostata in `references/formats/*.md` (14 file, uno per
  format). Aggiornato `references/05-format-selector.md` con nota "carica SOLO il
  file del format scelto".
- `SKILL.md` frontmatter description compattato (15 → 7 righe).

### Added
- `fixtures/` con 3 fixture gold standard:
  - `01-ugc-clean.md` — UGC well-formed (expected: all pass).
  - `02-vsl-slop.md` — VSL rotto intenzionalmente (expected: 4 linter fail).
  - `03-founder-mixed.md` — Founder con 2 warning intenzionali (expected: pass con
    note).
- `evals/README.md` + `evals/run.py` — regression suite. `python3 evals/run.py`
  ritorna "✓ 12/12 checks passed".

### Removed
- `PORTABLE-master-prompt.md` e `PORTABLE-BUNDLE.md` — sostituiti da
  `bundle-skill.sh` nel brain `landi-brain` (genera prompt on-demand, no
  duplicazione).

---

## [1.0.0] — 2026-08-20

### Added
- Prima release skill `video-ads-script-writer` (poi rinominata skill repo su
  GitHub a `landi-video-scriptwriter`).
- `SKILL.md` (196 righe) — workflow passo-passo Claude Code.
- `AGENTS.md` — variante Codex CLI del workflow.
- `references/` (10 file):
  - `00-brand-lookup.md` — come caricare brand-context.
  - `01-hook-system.md` — teoria hook a 4 layer.
  - `02-writing-principles.md` — regole anti-AI writing.
  - `03-output-contract.md` — specifica formato output tabellare.
  - `04-bilingual-it-us.md` — regole IT/US-EN.
  - `05-format-selector.md` — quale format quando.
  - `06-broll-generation.md` — hint visivi.
  - `07-review-gates.md` — policy 4-gate QA.
  - `formats-guide.md` — parti 1-3 e 5-6 (strategia, stile, sintassi, blocchi di
    vendita, framework).
  - `hook-types-library.md` — 20 archetipi di hook.
- `scripts/` (4 linter Python):
  - `format-lint.py` — contratto tabellare.
  - `hook-lint.py` — regole hook.
  - `voice-lint.py` — AI-writing tells.
  - `grounding-check.py` — fact vs flavor.
- `.claude/agents/`:
  - `voice-reviewer-landi.md` — reviewer indipendente voice.
  - `grounding-reviewer-landi.md` — reviewer indipendente grounding.
- `.claude/hooks/gate-check.py` — Stop hook advisory mode.
- `.claude/settings.json` — wiring hook.
- `.gitignore` — esclude brand-context locale, runs/, settings.local.json.
