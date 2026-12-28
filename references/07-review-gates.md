# 07 - Review Gates

Sistema di enforcement in 4 gate per ogni brief script consegnato. I gate girano
in ordine, ognuno ha un linter meccanico + un reviewer che giudica. Design:
**avvisatorio di default, bloccante solo su fabricated facts o density alta**.

> **Regola cardinale del gate Grounding:** `fact` vs `flavor`. I prezzi, gli
> spec e i claim di prodotto inventati tracciano o fanno bounce. I **numeri e le
> percentuali senza fonte** non fanno piu' bounce silenzioso: attivano il
> **claim flag** (due versioni, scelta a Matteo, vedi Gate 4 e
> `docs/claim-strategy.md` del Brain). Il linguaggio del cliente non tracciato è
> solo un warning con label "illustrativo", **non** blocca la consegna. Una
> singola frase parlata non perfettamente coperta da `verbatim.md` non ferma
> tutto.

---

## Ordine di esecuzione

```
Format → Hook → Voice → Grounding
```

- **Format** è precondizione: se il brief non ha le tabelle giuste, i gate a
  valle non possono nemmeno leggerlo. Bounce di Format ferma la catena.
- **Hook** e **Voice** sono indipendenti: si possono eseguire in parallelo dopo
  Format ok, ma di norma si esegue Hook prima (le riscritture voice possono
  toccare le stesse righe).
- **Grounding** è ultimo: giudica dati e fonti su script formattato e voiceato,
  perché una riscrittura voice può togliere una frase inventata.
- **I due reviewer indipendenti** (Voice e Grounding) partono insieme, in un solo
  messaggio, dopo che i quattro linter sono puliti. Il motivo dell'ordine qui
  sopra resta valido: per questo, se uno dei due cambia o rimanda indietro una
  riga, l'altro la rilegge. In cambio di una rilettura in più, di rado, si
  risparmia il tempo del più breve dei due nel caso comune, in cui entrambi
  passano `[proposta di Claude, ok di Matteo 2026-12-17]`.

---

## Prima della bozza e dopo il sì di Matteo

`[proposta di Claude]` Lo script esce prima in chat (`12-umano-nel-loop.md`) e
Matteo lo approva prima della compilazione. Prima di mostrarlo passa dalla
lettura ad alta voce, da `voice-lint.py` su un file temporaneo e da un controllo
fact vs flavor a mano e da un controllo di realismo delle scene (Gate 4):
`grounding-check.py` legge solo le righe delle tabelle e sulla bozza non
analizza nulla.

Per uno script completo, prima di mostrarlo gira anche l'esperto di vendita
(`14-review-esperto-vendita.md`, in BOZZA). Sta fuori dai 4 gate, perché consiglia e
non boccia, e non ha una ricevuta. L'aggiunta e il momento in cui gira sono
`[dichiarato: Matteo, 2026-12-22]`.

La catena sotto gira per intero sul brief compilato, dopo il sì. Se un gate chiede
di cambiare una riga di parlato approvata, la riga com'era e com'e' diventata va a Matteo e non
si riscrive in silenzio. Le correzioni che non cambiano parole (punteggiatura,
trattini lunghi) e quelle a testo on-screen, visual e note per l'editor non
chiedono conferma.

---

## Gate 1 - Format (contratto tabelle)

**Linter:** `scripts/format-lint.py <draft>`
**Reviewer indipendente:** non richiesto.
**Riferimento regole:** `references/03-output-contract.md`.

**Controllo manuale delle note per l'editor.** Per ogni cella compilata,
controlla che l'editor sappia quale clip o testo aggiungere. Verifica che split
screen e B-roll siano adatti al format e che gli eventuali link aprano le clip
indicate. Svuota le celle dove basta il girato del creator.

**Bounce (finding):**
- Header Tabella 1 diverso da `Module | Cosa devi dire | Cosa far vedere | Note per Editor`
- Header Tabella 2 diverso da `Module | Selling Block | Cosa devi dire | Cosa far vedere | Note per Editor`
- Header Tabella 3 (se presente) diverso da `Clip | Funzione narrativa | Indicazioni per il creator`
- CTA mancante in Tabella 2
- Placeholder non compilati (`{compilare}`, `TBD`, `TODO`, `___`, `[insert`, `<insert`, `[nome]`, `[brand]`)
- Sintassi `Testo on-screen:` senza contenuto dopo i due punti
- Naming Module fuori pattern (`Hook \d+( \(per editor\))?`, `Body \d+`, `CTA`)

**Warning (passa con nota):**
- Cella "Cosa devi dire" > 40 parole (brief scannerizzabile)
- Selling Block tag fuori libreria (elenco in `03-output-contract.md`)
- "Cosa far vedere" contiene indicazioni editor (`sfx:`, `text overlay:`, `fade to`)

**Ricevuta:** blocco `## Format Review: ships | bounced` in coda al brief.

---

## Gate 2 - Hook (regole hook system)

**Linter:** `scripts/hook-lint.py <draft>`
**Reviewer indipendente:** non necessario finché sono regole deterministiche.
**Riferimento regole:** `references/01-hook-system.md` § 2, 4, 5, 8, 10.

**Bounce (finding):**
- Numero hook base ≠ 3 (default) senza richiesta esplicita
- Testo on-screen mancante in "Note per Editor" per una riga hook
- Testo on-screen copiato dal parlato (similarity > 90%)
- Lunghezza testo on-screen fuori range 1-14 parole
- Brand/prodotto (da `_manifest.md`) nel "Cosa devi dire" dell'hook (primi 3s regola)
- Ricombinazione senza `(per editor)` nel Module

**Warning (passa con nota):**
- Diversità tra hook 1-2-3 sotto soglia (Jaccard > 0.6 su parole ≥ 4 lettere)
- Testo on-screen identico tra due hook base: ogni variante porta un on-screen
  diverso e coerente con il suo parlato (`hook-lint.py`, `AP-02`)
  `[dichiarato: Matteo, 2026-11-19]`
- Due hook base con la stessa ossatura, anche se parole e visual cambiano
  (`01-hook-system.md` §3) `[dichiarato: Matteo, 2026-12-28]`. Lo controlla chi
  rilegge, il linter non riconosce l'ossatura
- Hook che racconta un momento preciso e lo interrompe a metà con il prodotto,
  quando il body non continua quel racconto (`01-hook-system.md` §6.0a,
  `[dichiarato: Matteo, 2026-12-28]`). Lo controlla chi rilegge
- Hook che mette in dubbio il nostro prodotto (principio 34 di
  `02-writing-principles.md`) `[dichiarato: Matteo, 2026-12-28]`. Si riscrive
  prima della consegna, e lo controlla chi rilegge
- Segnali audience assenti (nessun marker Target/Problema/Categoria)
- Prime 3 parole da throat-clearing italiano ("allora", "quindi", "insomma",
  "beh"), solo per hook da narratore ed educational VSL
  `[dichiarato: Matteo, 2026-10-14]`. Non vale per hook di dialogo comico o tra
  amici, né per ads in cui una persona si sfoga o racconta online (yapper).
  Il linter legge il format dalla riga `Format:` dell'intestazione: se manca, il
  warning resta con una nota. Il linter segna anche "ecco", "senti", "cioè", che
  questo elenco non cita: allineamento `da definire con Matteo`
- Aggancio Body 1 non verificabile senza indicazione taglio in "Note per Editor"
- Awareness assegnata guardando il prodotto nel finale invece della convinzione
  dello spettatore a cui si rivolge l'apertura. Il reviewer confronta tag e
  battuta di ogni hook
  (`01-hook-system.md` §1).

**Ricevuta:** `## Hook Review: ships | bounced` con lista warning se ci sono.

---

## Gate 3 - Voice (anti-AI-slop parlato)

**Linter:** `scripts/voice-lint.py <draft>`
**Reviewer indipendente:** agent `voice-reviewer-landi` (contesto fresco,
non ha scritto il draft).
**Riferimento regole:** `references/02-writing-principles.md` non-negoziabili 1-4,
`references/10-parlato-ritmo-e-ponti.md` (continuita', ponti, ritmo, aforismi,
passivo, lettura ad alta voce) e, per l'italiano,
`references/11-italiano-parlato.md` (calchi, burocratese, brochure, grammatica da
traduzione, riferimenti non introdotti: giudizio del reviewer, il linter ne vede
poche).

### Soglie

- **Density < 0.3 flag/riga** (flag per riga non vuota) → passa
- **Density ≥ 0.3** → flagged, il reviewer decide se rerun
- **Cluster: 3+ tell nella stessa riga hook** → flagged sempre, rerun quell'hook
- **Verbatim exemption:** se una frase è esatta match in
  `brand-context/verbatim.md`, non è flag anche se contiene parola dalla lista
  banned. Il reviewer verifica il match e mantiene la frase.

### Bounce (reviewer verdict `flagged`):

- Trattino lungo `—`, oppure trattino medio `–` usato come punteggiatura. Il
  trattino medio resta ammesso per intervalli e coppie reali, per esempio
  `15–20 secondi` o `origine–destinazione`.
- Cluster di tell in un hook
- Pattern "non è solo X, è Y" e varianti
- Falso contrasto in tutte le sue forme: "Non è X. È Y.", "il punto non è X, ma
  Y", "non si tratta di X, ma di Y", "non stiamo dicendo X, stiamo dicendo Y",
  "sembra X e invece è Y". Passa solo se risponde a un'obiezione nominata
  davvero nello script
- Impalcatura a comando fuori da CTA e istruzioni d'uso: "Smetti di X, inizia a
  Y", "Basta con X", "Devi smettere di X", "Non fare X, fai Y"
- Serie di tre o più frasi senza verbo che non corrisponde a stacchi, clip o
  beat dichiarati nelle Note per Editor. **Un frammento singolo dentro una
  battuta non è flag**: la soglia è la serie da tre in su (`10-parlato-ritmo-e-ponti.md` R7)
- Enfasi in maiuscolo dentro il parlato fuori dai casi ammessi (parola intera
  detta con urlo o molta enfasi, seguita da `!` o da `?` legato a uno shock,
  `02-writing-principles.md` principio 23): va spostata in Note per Editor come
  indicazione di delivery
- Domande retoriche auto-poste, tranne le tre della lista bianca ("E sai qual è
  il punto?", "E sai qual è la cosa interessante?", "E sai cosa succede?")
- Puffery / brochure register
- CTA da ad-speak
- Ponti signposted **fuori dalla lista bianca**. I ponti approvati da Matteo
  (`10-parlato-ritmo-e-ponti.md` R3) non sono flag: "Senti,", "Guarda,",
  "Ti spiego una cosa.", "Pensa a questo.", "E sai qual è il punto?",
  "Cioè, nella pratica,", "Ti faccio un esempio.", "E questo significa che",
  "Il punto è che", "E lì è dove cambia tutto.", "Ma c'è un altro aspetto.",
  "E questo porta a un altro problema.", "E sai qual è la cosa interessante?",
  "Ed è esattamente per questo che", "E sai cosa succede?",
  "E il conto arriva sempre.". Restano bounce le formule della stessa famiglia
  che non sono in lista, e un ponte approvato usato due volte nello stesso
  script o due volte nella stessa battuta
- Category entry point implicito quando regge il messaggio: un neofita deve
  capire occasione, categoria e azione senza avere il brief davanti
- Un confronto centrale lascia aperta un'obiezione che puo' ribaltarne il
  significato, per esempio un prezzo piu' alto che potrebbe lasciare la camera
  vuota. Il reviewer chiede una domanda e una risposta nel parlato, non un
  claim generico (`02-writing-principles.md` principio 28).
- Un controllo del prodotto viene nominato senza spiegare cosa puo' scegliere
  l'utente al primo incontro, per esempio "imposto i limiti" senza dire che
  riguardano il prezzo minimo e massimo (`02-writing-principles.md` principio
  28).
- Il prodotto promette di togliere lavoro ripetitivo, ma il body mette in primo
  piano impostazioni e controlli manuali e fa sembrare l'automazione un nuovo
  compito quotidiano. Il reviewer verifica che il lavoro ricorrente resti al
  prodotto e l'intervento della persona sia presentato come eccezione
  (`02-writing-principles.md` principio 28).
- Formula generica che sostituisce l'informazione concreta, per esempio "buon
  punto di partenza", "momento giusto", "informazioni utili" o "opzione piu'
  adatta"
- Residuo conversazionale dell'assistente dentro il deliverable
- Traduzione grammaticalmente corretta ma generica o non nativa nel mercato di
  destinazione
- **Aforisma o frase a effetto nel body**: frase corta, simmetrica e astratta
  che suona come una citazione ("Il rischio non cresce con te. Si moltiplica
  per te."). Ammessa solo nella CTA che chiude un open loop, e nel tag comico
  di un personaggio con quella voce. Il linter becca solo la variante col
  "non": questa voce è **giudizio del reviewer** (`AP-21`)
- **Blocchi scollegati**: leggendo il parlato con la colonna `Selling Block`
  coperta si sente dove inizia un blocco nuovo. Le fasi narrative restano,
  la giuntura manca (`AP-22`, `10-parlato-ritmo-e-ponti.md` R2)
- Density complessiva alta

### Passaggio performer (giudizio del reviewer)

Base: la proposta di un progetto cliente del 2026-10-13, nata perche' chi doveva
doppiare uno script di podcast animato ha corretto tutte le righe di parlato e il
linter dava zero flag sia sul testo originale sia sul rivisto. Approvato da
Matteo il 2026-11-20 e tenuto il 2026-12-17 (`dichiarato: Matteo, 2026-12-17`:
"Tienilo"). Le sette domande sono la bozza di Claude (`inferito`, base: le
correzioni del progetto cliente), non provate su un secondo caso. Non e' un
controllo del linter: nessuno script vede queste correzioni.

Il reviewer rilegge ogni battuta con la lente di chi la recita e per ogni battuta
si chiede:

- c'e' un verbo piu' corto, o un verbo che regge direttamente il complemento?
- i pronomi sono attaccati al verbo ("dammelo", non "dai a me quello")?
- il presente regge il futuro prossimo ("domani lo compro", non "lo comprero'")?
- ci sono calchi dall'inglese (li tratta anche `11-italiano-parlato.md`)?
- un intercalare si ripete (stessa parola di riempimento in piu' battute)?
- la battuta ripete un'informazione gia' implicita?
- la parola su cui atterra la battuta e' quella che deve restare in mente?

La ricevuta riporta `Passaggio performer: eseguito su N battute, M riscritte`.
Il passaggio si aggiunge alla lettura ad alta voce (R10) e non la sostituisce.

### Warning (passa con label):

- **Alternativa a/b nella cella del parlato** ("papi / papa'", due versioni della
  battuta separate da "oppure" o da una barra). Nello script resta una sola
  versione e la scelta e' di Matteo, che la fa sulla bozza in chat prima di
  pubblicare (`12-umano-nel-loop.md`, seconda fermata) `[dichiarato: Matteo,
  2026-12-17]`. Il verdetto e' warning e non rifiuto `[inferito, base: la sua
  richiesta del 2026-12-17 di regole meno rigide]`. L'alternativa si propone solo
  quando cambia il target: per uno script a una mamma che dice "mio marito",
  l'alternativa per il padre dice "mia moglie" `[dichiarato: Matteo,
  2026-12-17]`. Arriva a Matteo in chat e non resta nella cella. Che diventi una
  variante separata dello script e' `[proposta di Claude]`.
- Singolo tell isolato in body (< 3 nella riga)
- Vocabolario "importance-inflator" senza altri tell nella riga
- Tre o più frasi di fila che iniziano con la stessa parola dentro lo stesso
  blocco: warning al reviewer, che decide se è anafora voluta o piattume
- **Ritmo piatto**: quattro o più frasi nello stesso blocco tutte nella stessa
  fascia di lunghezza (scarto massimo 2 parole). Il reviewer decide se è voluto
  (`AP-24`)
- **Passivo o nominalizzazione nel parlato**: `viene applicato`, `è stato
  studiato`, `la gestione di X comporta`. Warning, perché l'agente davvero
  irrilevante e il registro di personaggio restano legittimi (`AP-23`)
- **Modali impilati e perifrasi causative nel parlato** ("riesco a vedere" dove
  basta "vedo", "fa si' che mangi" dove basta "fa mangiare"). Warning del
  reviewer, non del linter: R8 esteso. Solo sopra i 90 secondi e mai in yapper, UGC
  tradizionale, street interview e podcast `[dichiarato: Matteo, 2026-12-28]`
- **Nessun ponte dichiarato tra i blocchi**: nessun blocco dopo Body 1 apre con
  un connettivo di collegamento. Warning documento, non di riga (`AP-22`)
- **Aforisma sospetto**: due frasi consecutive brevi che finiscono con la stessa
  parola. Evidenza per il reviewer, che verifica se è un aforisma (`AP-21`)

**Ricevuta:** `## Voice Review: ships | flagged` con density prima/dopo e lista
flag risolti.

**Riga obbligatoria nella ricevuta.** La ricevuta contiene sempre
`Lettura ad alta voce: eseguita su N blocchi, M riscritti`. Il test e' descritto
in `10-parlato-ritmo-e-ponti.md` R10: ogni blocco letto ad alta voce una volta
sola, senza fermarsi. Senza quella riga il brief non e' consegnabile, anche se
tutti i linter sono clean: nessuno script arriva in produzione senza essere stato
detto a voce almeno una volta.

### Lista pattern (bozza, da validare)

Elenco patterns per `voice-lint.py`. **Questa lista è la fonte di riferimento.**
I pattern nel Python sono una seconda copia, scritta a mano: si modificano
insieme. `scripts/check-voice-patterns-sync.py` (lanciato da `evals/run.py`)
confronta le due copie e segnala ogni differenza `[proposta di Claude, ok di
Matteo 2026-12-17]`.

#### Vocabolario flaggato (density flag)

**Importance-inflator:**
`cruciale`, `fondamentale`, `essenziale`, `indispensabile`, `primario`,
`vitale`, `imprescindibile`

**Texture words:**
`armonioso`, `sinergico`, `olistico`, `meticoloso`, `meticolosamente`,
`raffinato`, `sofisticato`, `impeccabile`, `sfaccettato`, `poliedrico`

**Transformation verbs:**
`trasformare`, `trasforma`, `rivoluziona`, `rivoluzionare`, `sblocca`,
`sbloccare`, `potenzia`, `potenziare`, `eleva`, `elevare`, `amplifica`,
`amplificare`, `ottimizza`, `ottimizzare`, `massimizza`, `massimizzare`

**Brochure adjectives:**
`rinomato`, `impareggiabile`, `senza pari`, `senza precedenti`, `pluripremiato`,
`straordinario`, `eccezionale`, `curato`, `su misura`, `esclusivo`

#### Pattern regex

**Negative parallelism** ("non è solo X, è Y", non-negoziabile #1 bis):
- `non è solo`, `non è soltanto`
- `non solo ... ma anche`
- `non solo ... ma addirittura`
- `più che X, è Y`
- `non un semplice X, ma un Y`

**Inflated significance:**
- `rappresenta una svolta`
- `segna un punto di svolta`
- `apre un nuovo capitolo`
- `un nuovo modo di`
- `una nuova era`

**Manufactured-intimacy opener:**
- `posso essere onesto con te`
- `parliamoci chiaro`
- `diciamocelo`
- `te lo dico chiaramente`
- `voglio essere sincero`

**Rhetorical self-question:**
- `Sembra familiare?`
- `Assurdo, vero?`
- `Ti dice qualcosa?`
- `Sai qual è la cosa peggiore?`
- `Onestamente?`
- `Sai cosa penso?`

**Throat-clearing opener:**
- `Nel mondo di oggi`
- `In un mondo dove`
- `Ai giorni nostri`
- `Immagina di`
- `Immagina questo:`
- `Diciamocelo:`

**Puffery / brochure register:**
- `esperienza premium`
- `esperienza unica`
- `curato nei minimi dettagli`
- `attenzione al dettaglio`
- `impegno per l'eccellenza`
- `nel cuore di`

**Signposted transition:**
- `Ecco la verità:`
- `Ecco perché:`
- `Ecco il punto:`
- `La cosa migliore?`
- `Il segreto?`
- `E qui viene il bello:`
- `Il risultato?`

**Pristine CTA (ad-speak):**
- `Non aspettare oltre`
- `Non perdere tempo`
- `Cambia la tua vita`
- `Meriti di`
- `Unisciti a migliaia`
- `Scopri di più oggi`
- `Ordina ora`

**Audience enumeration:**
- `che tu sia X o Y`
- `sia se X sia se Y`

**Balanced triplet:**
- tre elementi nella stessa frase, stessa lunghezza, coordinati (regex
  generica funziona su italiano)

**Copula avoidance:**
- `offre un'esperienza`
- `offre una gamma`
- `garantisce risultati`
- `fornisce una soluzione`

**Astrazioni vuote:**
- `la nostra soluzione`, `la vostra esperienza`, `il tuo percorso`,
  `il tuo viaggio` senza sostantivo concreto adiacente

**Impalcatura generica / specificita' apparente:**
- `un buon punto di partenza`
- `questo e' il momento giusto`, `e' un buon momento`
- `inizia a prendere forma`
- `dai una prima occhiata`, `dai un'altra occhiata`
- `fa parte dei tuoi programmi`
- `aggiungilo al tuo itinerario`
- `informazioni utili`
- `l'opzione piu' adatta`
- `tutto quello che ti serve`

**Residui dell'assistente:**
- `Certo, ecco...`
- `Di seguito trovi...`
- `Come richiesto...`

**Calchi / impalcatura inglese da controllare in output US:**
- `a good place to start`
- `start with the...`
- `take a first look`, `take another look`, `take one more look`
- `part of your plans`
- `fits into your trip/journey/routine`
- `useful information`, `useful updates`
- `the option that fits your...`

**Curly/straight quote mix:** stesso pattern Slagle.

**Em-dash cadence:** stesso pattern Slagle (2+ trattini nella stessa riga).

**Falso contrasto (regex, alta precisione):**
- `non e'/è un|una|uno ... . E'/È ...`
- `il punto non e'/è ... ma`
- `non si tratta di ... ma`
- `non stiamo dicendo ... stiamo dicendo`
- `sembra ... e invece e'/è`
- non flaggare la risposta a un'obiezione nominata ("Troppo pesante per
  l'estate? No: ...")

**Impalcatura a comando (regex, alta precisione):**
- `smetti/smettila/smettetela di|con`
- `basta con il|la|i|le|gli|lo|l'`
- `devi smettere di`
- `non <verbo>are ..., <imperativo>`
- non flaggare CTA e istruzioni d'uso ("Link in bio, usa SARA20", "Ne metti due
  gocce la sera")

**Ponti ammessi (esenzione, batte ogni pattern di questa lista):**
- apertura: `Senti,`, `Guarda,`, `Ti spiego una cosa.`, `Pensa a questo.`,
  `E sai qual è il punto?`
- sviluppo: `Cioè, nella pratica,`, `Ti faccio un esempio.`,
  `E questo significa che`, `Il punto è che`
- collegamento: `E lì è dove cambia tutto.`, `Ma c'è un altro aspetto.`,
  `E questo porta a un altro problema.`, `E sai qual è la cosa interessante?`
- chiusura: `Ed è esattamente per questo che`, `E sai cosa succede?`,
  `E il conto arriva sempre.`
- La lista è chiusa e decisa da Matteo (`10-parlato-ritmo-e-ponti.md` R3,
  `[dichiarato: Matteo, 2026-09-25]`). Una riga che contiene uno di questi ponti
  non viene flaggata come `signposted transition` né come
  `rhetorical self-question`. Ripetizione e accumulo restano al reviewer: il
  linter non conta quante volte un ponte torna nello script.

**Aforisma per eco (regex, bassa precisione, warning):**
- due frasi consecutive di massimo 9 parole che finiscono con la stessa parola
  ("...cresce con te. ...moltiplica per te.")
- è evidenza, non verdetto: il reviewer verifica se è aforisma (`AP-21`) o
  ripetizione voluta (principio 13)
- l'aforisma con la metà negata lo becca già il falso contrasto

**Ritmo piatto (warning):**
- quattro o più frasi nella stessa cella con scarto di lunghezza massimo 2
  parole (`AP-24`)

**Passivo e nominalizzazione (warning):**
- `viene/vengono + participio`
- `è stato/è stata/sono stati + participio`
- `la|il <nome in -zione/-mento> di|del|della ... + verbo`
- warning e non bounce: agente irrilevante e registro di personaggio restano
  legittimi (`AP-23`)

**Ponte mancante tra blocchi (warning di documento, non di riga):**
- nessun blocco `Body 2`, `Body 3`, ... apre con un connettivo di collegamento
  (lista bianca, oppure `E`, `Ma`, `Perché`, `Quindi`, `Poi`, `Allora`, `Invece`,
  `Adesso`, `Ora`; gli ultimi tre sono `[dichiarato: Matteo, 2026-12-02]`, che li ha
  confermati ("ci sta"): i suoi brief 2025 aprono i moduli cosi, e `Inoltre` resta fuori
  perche' e' un connettore scritto, AP-10)
- un solo warning per brief, serve a mandare il reviewer a leggere le giunture
  (`AP-22`)
- nei dialoghi (la maggior parte dei blocchi apre con l'etichetta di chi parla,
  `A:` o `B:`) il controllo si salta: il collegamento è la risposta all'altro e
  lo giudica il reviewer `[dichiarato: Matteo, 2026-10-14]`

**Giudizio del reviewer, non del linter:** serie di frammenti senza montaggio
che la regga, varietà degli attacchi di frase, maiuscole di enfasi fuori dai casi ammessi,
aforismi senza metà negata, giunture tra i blocchi, esito della lettura ad alta
voce. Sono valutazioni di contesto e di produzione, quindi restano al Voice
reviewer.

**Trattino lungo e trattino medio:**
- `—` presente ovunque: flag
- ` – ` tra due proposizioni: flag
- intervalli numerici e coppie reali senza spazi: non flaggare

### Pattern da NON flaggare (falsi positivi comuni italiano)

- `praticamente`, `sostanzialmente`, `letteralmente`. Spesso naturali nel
  parlato spontaneo, flaggare solo se in cluster
- `insomma`, `comunque`. Legittimi nel parlato, warning solo se apertura di un
  hook da narratore o educational
- Verbatim customer che contengono parole flaggate → esente per definizione
- Trattino medio in un intervallo o in una coppia reale (`15–20`,
  `origine–destinazione`)

---

## Gate 4 - Grounding (fact vs flavor)

**Linter:** `scripts/grounding-check.py <draft> brand-context/`
**Reviewer indipendente:** agent `grounding-reviewer-landi` (contesto fresco).
**Riferimento regole:** `references/00-brand-lookup.md`, questo doc,
`docs/claim-strategy.md` del Brain (nel cliente: `landi-system/.../docs/claim-strategy.md`).

### Regola cardinale: fact vs flavor

- **FLAVOR** (linguaggio, tono, modo di dire, frase "sounds like customer"):
  se non traccia a `verbatim.md` → **WARNING**, aggiungi label
  `Tono: illustrativo, non verbatim verificato` sulla riga. Non blocca.
- **PROMESSA DI SCOPO** (a cosa serve il prodotto, quale problema affronta, come
  lo fa in termini generali; opinione qualitativa di clienti sostenuta da molte
  recensioni; funzioni che Matteo o il cliente hanno confermato): e' libera, non
  e' FACT e non fa **BOUNCE**. Non va tracciata riga per riga. Se la riga
  descrive un meccanismo con dettagli che il `brand-context` non documenta (quali
  eventi, di quanto si muove il prezzo), il dettaglio non si inventa e la
  promessa resta generale.
- **FACT** (numeri, %, prezzi, spec prodotto, claim performance, health claim):
  se non traccia a nessun file `brand-context/*.md` → **BOUNCE**.
  Rerun senza il fatto, o con fonte verificata.
- **Iperbole del parlato:** non classificare come FACT una battuta solo per
  parole assolute. "In tempo zero" e "avrà già sistemato tutto" possono
  significare, nel dialogo, rapidita' o sollievo senza promettere una durata
  o un esito garantito. Valuta tono, contesto, testo on-screen e visual. Se
  questi trasformano il modo di dire in una promessa letterale, verifica la
  promessa come FACT; altrimenti conserva la voce del personaggio.

### Realismo di storia e scene `[dichiarato: Matteo, 2026-12-17]`

Una storia o una scena irrealistica per il target non viene riconosciuta e non
vende. Il reviewer legge buyer persona e situazioni trigger della ricerca e
giudica ogni storia, scena e dialogo, nel parlato, in Cosa far vedere e nei
B-roll. Il giudizio e' del reviewer, non di un linter: `grounding-check.py` non
lo vede. Test e dettagli: `02-writing-principles.md` principio 31.

- Scena che contraddice la ricerca (personaggio fuori target, luogo, ora o gesto
  che la persona non ha, reazione o esito che la ricerca smentisce):
  **BOUNCE** `[dichiarato: Matteo, 2026-12-28]`.
- Scena che la ricerca non descrive e non contraddice: **WARNING**, label
  `Scena: proposta, senza fonte nella ricerca`, e Matteo la vede
  `[dichiarato: Matteo, 2026-12-28]`.
- Scena con fonte (ID di persona, situazione trigger o `frase-`): passa.
- Esagerazione comica in Skit, Mashup, podcast animato o animazione AI: passa se
  la situazione di partenza e' una che il target vive `[proposta di Claude]`.

### Fallback verbatim sottopopolato

Se `brand-context/verbatim.md` (e i `products/*/verbatim.md`) hanno **meno di
~20 righe utili di contenuto** o sono al livello template `(compilare)`:

- Il gate **salta** il controllo flavor.
- Emette nota: `verbatim sottopopolato, controllo flavor saltato; solo
  fact-check attivo`.
- Nessun bounce per assenza tracciamento flavor.
- Reviewer segnala nel receipt: `UNVERIFIED VOICE: skipped (verbatim empty)`.

### Bounce (finding fact):

- Feature o integrazione con nome proprio, piano, prezzo o condizione di
  contratto senza corrispondenza in `positioning.md` o
  `{prodotto}-positioning.md` (le promesse di scopo non rientrano qui)
- Named result (nome persona + risultato) non tracciato
- File brand-context cited che non esiste

> I **numeri/percentuali senza fonte** non sono piu' qui: vanno al claim flag
> sotto (non bounce).

### Claim flag, numeri senza fonte (claim-strategy attivo)

Quando un numero o una percentuale nel brief non ha fonte in `brand-context`, il
gate **non lo spedisce in silenzio e non lo cancella**: emette un **claim flag**
(vedi `docs/claim-strategy.md` del Brain). Per ogni claim numerico scoperto:

- scrive **due versioni** della riga: quella **sicura** (qualitativa, senza il
  numero) come default, e quella **aggressiva** con il numero, marcata;
- se il claim regge come esperienza in prima persona, aggiunge una terza
  versione **come testimonianza / commento cliente**, solo con verbatim reale
  (`brand-context/verbatim.md`): un numero inventato resta inventato anche tra
  virgolette di un cliente;
- spiega in **una frase semplice** perche' lo segnala (niente gergo, niente
  "tipo rischio");
- la scelta resta a Matteo. Il flag e' **interno**, non entra mai nell'asset.

**Categorie regolate** (salute, medico, finanza): flag **sempre**, default piu'
sicuro, ma la versione aggressiva viene comunque proposta con una riga che
ricorda che qui il rischio e' piu' alto e dipende dal brand. Nessuno stop duro.

**Altra opzione: voce di categoria.** Quando la cifra e' del brand o ha una
conferma, ma il prodotto non la prova da solo, la riga puo' avere la categoria o
il meccanismo come soggetto e niente nome del prodotto (`docs/claim-strategy.md`,
sezione "Spostare il claim sulla categoria e sul meccanismo"). Cambia a chi e'
attribuita l'affermazione, e la fonte della cifra resta richiesta. Se la riga
passa dalla categoria al prodotto con lo stesso numero, il gate la tratta come
claim del prodotto. Va proposta nel flag accanto alle altre versioni.

Gli altri fact non numerici inventati (nome persona, feature con nome proprio,
file inesistente) restano **bounce**: il claim flag riguarda i numeri come leva
persuasiva e la fabbricazione di fatti verificabili di prodotto resta fuori.
Le promesse di scopo del prodotto non sono fact e non fanno bounce.

**Ricevuta claim flag:** blocco `## Claim Flag` in coda, una voce per claim con
le due/tre versioni e la frase di spiegazione.

### Warning (label, non bounce):

- Frase "sounds like customer" non tracciata in verbatim (aggiungi label)
- Verbatim untraceable ma register-coherent (label illustrativo)

**Ricevuta:** `## Grounding Review: grounded | bounced` con:
- `FABRICATED FACTS: <lista o "none">`
- `UNVERIFIED VOICE: <lista o "none / skipped">`
- `REQUIRED TO RE-SHIP: <shortlist>`

---

## Modalità di enforcement (Stop hook)

Se la revisione finale salta esce un avviso e la consegna passa `[dichiarato:
Matteo, 2026-12-28]`.

Il file `.claude/hooks/gate-check.py` verifica in modalità **advisory**:

- Detecta output-shape brief-Landi (header "Tabella 1 - Hooks" o
  `Module | Cosa devi dire`).
- Se rilevato + mancano tutti e 4 i receipts:
  - **Non blocca** la consegna.
  - Emette systemMessage in testa: `⚠ Brief consegnato senza receipts. Voice/Grounding/Format/Hook Review non allegati. Considera rerun con gate attivi.`
  - Utente vede sia il brief sia la nota, decide.

### Upgrade a bloccante

Quando ti fidi delle soglie e vuoi enforcement duro:

1. Apri `.claude/hooks/gate-check.py`
2. Sostituisci `"decision": null, "systemMessage": ...` con
   `"decision": "block", "reason": ...`
3. Il turn viene rifiutato, il modello riesegue i gate prima di riconsegnare.

Non c'è configurazione via env: modifica esplicita perché sia decisione tua.

---

## Override manuale (utente)

Se un gate boccia e sei sicuro che sia falso positivo (pattern deliberato,
riferimento brand corretto, etc.):

Inserisci nel brief, prima delle ricevute:

```
Override: <gate>: <motivo breve>
```

Esempio:
```
Override: voice: "Trasformazione" è parola-chiave del brand, non copywriter tell
```

Il reviewer lo rispetta e passa a `ships` con nota. L'override resta nella
storia del brief per audit.

`hook-lint.py` legge le righe `Override: hook: <motivo>`: i suoi finding restano
visibili come warning con il motivo. Gli altri linter non leggono ancora gli
override (`inferito`).

---

## Manutenzione

- Modifica pattern voice: qui, sezione "Lista pattern". Il codice Python li
  legge/genera da questo file.
- Nuovo pattern non-italiano: aggiungi in `04-bilingual-it-us.md` + linka qui.
- Nuova soglia: qui, non nel codice.
- Nuova regola hook: `01-hook-system.md` + aggiorna Gate 2 sopra.
- Nuova regola format: `03-output-contract.md` + aggiorna Gate 1 sopra.

Vedi `UPDATE-MAP.md` per la governance completa.

---

*Skill di Matteo Landi. LinkedIn: https://www.linkedin.com/in/matteolandidigital/*
