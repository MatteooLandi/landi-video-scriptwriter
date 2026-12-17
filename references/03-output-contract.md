# 03 - Contratto di Output

Formato standard dell'output. Riferimento canonico: la struttura Notion a 3
tabelle. Le colonne sono in italiano.

Default consegnato: **3 hook + 2 hook corti + 1 body completo**, dove i corti sono
le righe `Hook4_solutionAware_short` e `Hook5_problemAware_short` (regola in
`01-hook-system.md`, sezione 5, `[dichiarato: Matteo, 2026-12-02]`). La tabella
B-roll si popola **solo su richiesta**.

Il contratto vale per la compilazione, che parte dopo l'approvazione di Matteo.
Lo script esce prima in chat, senza queste tabelle e senza visual, note per
l'editor, testo on-screen e Notion (`12-umano-nel-loop.md`, seconda fermata
`[dichiarato: Matteo, 2026-12-17]`). La bozza non usa le intestazioni
"Tabella 1" ne' le colonne del contratto: sono i segnali con cui lo Stop hook
riconosce un brief consegnato.

---

## Compilazione delle schede Notion

`[dichiarato: Matteo, 2026-11-14]` Nel database creativo Notion del cliente, per un nuovo brief video usa il template con icona 📽️ chiamato
`2601_01_specifica`. Identifica il template dalla lista dei template del
database, non dal solo nome di una pagina ordinaria. Non partire da una pagina
vuota e non costruire a mano una struttura alternativa.

1. Recupera il database di destinazione e il template video. Crea la scheda
   applicando quel template. Su una scheda esistente ancora vuota, applicalo
   prima di scrivere il brief. Se la scheda contiene già la testata e i
   database incorporati del template, non applicarlo di nuovo.
2. Dopo la creazione o l'applicazione, attendi che Notion abbia popolato la
   pagina. Rileggila finché risultano presenti la tabella iniziale e i
   database incorporati per Hooks, Scene Script e B-roll. Il successo della
   chiamata che applica il template, da solo, non prova che i blocchi siano
   pronti.
3. Solo dopo compila i campi della tabella iniziale e le proprietà della
   scheda. Recupera gli ID dei database incorporati **dalla scheda appena
   popolata**, poi compila le righe Hook, Body e CTA già predisposte nei
   rispettivi database. Crea righe aggiuntive solo se quelle esistenti non
   bastano. Compila il B-roll solo quando richiesto.
4. Non aggiungere tabelle Markdown di Hooks o Scene Script sotto i database del
   template e non creare database duplicati. Conserva i blocchi e le modifiche
   già presenti nella scheda.
5. Finita la compilazione, elimina le righe placeholder rimaste senza contenuto
   nei database Hooks, Scene Script e B-roll. Controlla prima che tutti i loro
   campi operativi siano vuoti; lascia soltanto le righe usate dal brief.

---

## Testata del brief (overview)

`[dichiarato: Matteo, 2026-11-14]` Il brief apre con una testata corta e
ordinata, una riga per campo. Chi produce deve capire in pochi secondi cosa
girare e cosa montare. Matteo ha accorciato a mano la testata di un brief Us vs
Them e il risultato e' il modello.

| Campo | Cosa contiene |
|---|---|
| Winning ads / Video reference | Il link al video di riferimento dello stile, se esiste. |
| Target Audience | Una frase. |
| Angle | Una frase sola, la tesi senza il suo sviluppo. Esempio: `La stessa camera non dovrebbe avere sempre lo stesso prezzo.` |
| Format | Il nome del format e, se serve, la forma. Esempio: `Us vs Them in forma di intervista`. |
| Note di editing | Prima riga in grassetto con il dispositivo visivo ricorrente (`Split-screen verticale: ...`). Poi una riga per regola, una sola informazione per riga: scritte fisse, chi parla, quando compare il testo, tag di target. Se qualcosa si regola solo al bisogno, una riga con freccia: `→ Se serve, rallentiamo le pause dei due attori mentre l'altro parla.` |
| Landing page | Il link. |
| Varianti da creare | Cosa si monta dallo stesso materiale. Esempio: `3 hook con lo stesso body, piu' una versione corta che parte direttamente dal Body 2`. |

Quando il brief usa `_creative-translation.md`, aggiungi dopo la testata una
nota corta `Traccia creativa (uso interno)` nella pagina e nel file del brief.
Scrivi l'ID dell'angolo, la tesi, gli ID F/N/H/S realmente usati, il link alla
fonte puntuale e la prova o il limite del claim. Per i tre hook indica quale H
e quale F hanno ispirato ciascuna apertura. Se Matteo cambia hook o body prima
di inviarlo al creator, aggiorna la nota sui passaggi cambiati. Una reference
nuova fornita da Matteo conserva il suo link anche senza ID della ricerca.
La nota resta fuori dalle tabelle operative del creator e dell'editor.
`[dichiarato: Matteo, 2026-11-27, richiesta di riusare fonti e hook della
ricerca nella scrittura; inferito: nota interna per mantenere la provenienza
nel brief]`.

Sotto la testata, in questo ordine:

- **Personaggi.** Ogni personaggio dice cosa rappresenta (`Sergio, rappresenta un
  proprietario con listino fisso`) e come risponde, in due righe al massimo. Se la
  scena si gira in modo piu' semplice, lo scrive (`Possono stare seduti alla
  scrivania`).
- **Props (cosa procurarsi).** Elenco corto di oggetti e asset. Se una parte la
  puo' fornire il team (una voce fuori campo con AI), lo scrive qui.
- **Indicazioni di massima registrazione raw.** Sono indicazioni di massima, con il
  piano B dentro: `Meglio 2 persone, ma se servisse una sola persona puo'
  interpretare entrambi.`

**Righe per il creator, accanto a `Indicazioni di massima registrazione raw`.**
`[dichiarato: Matteo, 2026-12-02]`: "ok" alle quattro righe e "scrivere come un
umano, e pensare che a leggere sara' un umano quindi non devono mai esserci
sbrodolate lunghe di testo". Ogni riga e' una frase corta, scritta come la direbbe
una persona. Base delle righe: la testata di due brief 2025 `[inferito]`.

- `Cosa registrare e come`: Step 1, il parlato con luce e audio puliti e il
  prodotto in mano. Step 2, le scene mute di `Cosa far vedere`, col nome del modulo.
- `Luoghi`: dove girare, per esempio casa, bar, auto.
- `Per gli hook`: registra solo fino ad Hook 3, il resto lo monta l'editor.
  Solo se ci sono righe `(per editor)`.
- `Se una scena non si puo' girare`: trova una soluzione con lo stesso concetto.

La regola visiva che vale per tutto il video sta una volta sola, in `Note di
editing`. Le righe delle tabelle la richiamano solo dove cambia.

Lo stesso vale per le scritte fisse e gli avvisi: una dicitura come "importi di
esempio" o "simulazione" sta una volta sola, in `Note di editing` o nella nota
della pagina, e non si ripete in ogni riga. `[inferito: Matteo ha tolto la
dicitura ripetuta da ogni riga di un brief, 2026-11-14]`

Il tag di target a schermo e' compatto: soglia e oggetto, in maiuscolo (`HOTEL DA
10+ CAMERE`). `[inferito: Matteo ha accorciato il tag di un brief, 2026-11-14]`

## Formattazione delle celle (Notion)

`[inferito: modifiche di Matteo alla pagina Notion di un brief Us vs Them,
2026-11-14]` Matteo ha rifinito a mano la pagina di un brief. Le scelte ripetute
diventano la formattazione standard, da confermare con lui.

- Nella colonna `Cosa devi dire` ogni battuta parte con l'etichetta di chi parla in
  grassetto (`**Voce fuori campo:**`, `**Sergio:**`). Una battuta per riga, con
  `<br />` tra una e l'altra.
- Un'alternativa o un adattamento dentro la battuta va in corsivo tra parentesi:
  `Danny *(o nome inventato)*`. Vale anche per il gesto di chi parla: `*(unisce i
  palmi delle mani con un gesto di lamentela)*`.
- In `Cosa far vedere` il personaggio si nomina con il ruolo in grassetto:
  `**Listino fisso** tiene in mano un listino stampato.`
- Una cella senza contenuto porta un trattino `-`, mai vuota. Succede nelle righe
  di sola variante per l'editor.
- Una riga solo per l'editor (variante di montaggio) porta il nome del hook con
  underscore e poi, tra parentesi, `(per editor)`: `Hook4_problemAware (per
  editor)`. Il nome prima della parentesi e' quello che l'editor usa per i file:
  nome del brief piu' nome della variante, tutto con underscore.
  Ogni riga di montaggio ha un numero nuovo, cosi' il nome del file e' unico, e
  l'etichetta ricorda il livello o il cluster dell'hook da cui parte; da dove parte
  lo dice la cella `Cosa devi dire` (`Hook1 + parti da Body 3`).
  `[dichiarato: Matteo, 2026-11-20]`
- `Hook 4 (per editor)` senza etichetta resta accettato ma non e' preferibile.
  `[inferito: stessa regola dell'hook base senza etichetta]`
- `[dichiarato: Matteo, 2026-12-02]` I due hook corti della batteria 3 + 2 si
  scrivono come righe `_short` con parlato proprio (non solo ricombinazione):
  `Hook4_solutionAware_short`, `Hook5_problemAware_short`.
- `[dichiarato: Matteo, 2026-11-20]` La versione corta di un hook usa lo stesso
  nome con `_short` in fondo (`Hook1_problemAware_short`), sempre come ultima
  aggiunta al nome. Una versione corta solo per l'editor si scrive
  `Hook1_problemAware_short (per editor)`. La nota di una variante dice da dove
  parte o a quale hook assomiglia: `Come Hook 2, ma senza "A Natale ..."`.
- Il testo on-screen sta su una riga a parte, dopo l'istruzione di montaggio.
- `[dichiarato: Matteo, 2026-11-19]` Una azione per riga. In `Cosa far vedere`, in
  `Note per Editor` e nei props di setup ogni istruzione sta su una riga (`<br />`
  tra una e l'altra), con il titolo in grassetto. I paragrafi lunghi non si
  leggono al volo.
- `[dichiarato: Matteo, 2026-11-20]` Brevi e schematiche. Le celle di `Cosa far
  vedere` e di `Note per Editor` e i props sono scritti il piu' corti e a elenco
  possibile: meglio un'istruzione corta di una completa. A capo dopo ogni frase.
  Creator ed editor non hanno tempo per leggere.
- `[dichiarato: Matteo, 2026-11-20]` Corte e comprensibili a tutti. Chi legge in
  fretta deve capire tutto lo stesso: si taglia il superfluo e mai il significato.
  Le regole su pronomi, sigle e verbi concreti stanno nella sezione
  "Comprensibilita' istruzioni produttive". `[inferito]` La fascia sopra 90
  dell'indice di leggibilita' di quella sezione non e' un motivo per allungare una
  cella: dice solo di controllare che l'istruzione sia completa.
- `[dichiarato: Matteo, 2026-11-19]` Una frase che spiega il perche' senza dare
  un'istruzione a chi registra o monta (`il cerchio rosso rende visibile il lavoro
  ripetuto`) non si scrive. Se un testo non aggiunge valore, si elimina.
- `[dichiarato: Matteo, 2026-11-19]` Il testo on-screen cambia con la variante:
  ogni hook ha un on-screen diverso dagli altri e coerente con cio' che quell'hook
  dice. Vedi `AP-02`.
- Si evidenziano in arancione solo le righe di cio' che qualcuno deve consegnare o
  fornire (`Da consegnare`, `Da fornire al team`).

## Numeri adattabili

`[dichiarato: Matteo, 2026-11-14]` Chi registra non sempre riesce ad avere gli
stessi numeri stampati, e il cliente puo' conoscere il proprio mercato meglio
dello script. Un brief di produzione si scrive in modo che i numeri si possano
cambiare senza rompere la scena.

- Gli importi, le quantita' e i dati che chi recita dice a voce sono esempi. Nel
  parlato vanno tra parentesi quadre (`[52] euro`). La testata lo dice una volta:
  `Numeri tra [parentesi]: sono esempi, usa quelli del tuo listino.`
- Il brief scrive la relazione da rispettare e lascia libero il valore: `12
  dicembre sotto il listino, 24 dicembre sopra, 13 marzo il prezzo piu' alto`.
  Qualunque numero scelga chi recita, la battuta deve restare vera.
- Il parlato che si registra una sola volta (voce fuori campo, hook) non contiene
  numeri sostituibili. Si riformula senza il numero: `sempre uguale, tutto
  l'anno`. La versione con `42 euro tutto l'anno` lega l'audio a un valore.
- Testo on-screen e note per l'editor non fissano il valore: `Sopra compare il
  prezzo di Sergio (nell'esempio 52 €)`.
- Gli oggetti di scena si scrivono con i numeri di chi recita: `Scrivi il prezzo del
  tuo listino (nell'esempio 52 €)`.
- Anche i nomi di fantasia si possono cambiare: `Danny (o nome inventato)`.
- Gli importi di esempio sono plausibili per il settore. Per una camera doppia
  vanno bene `52`, `48`, `61`, `64`; `42` e `38` suonano da esercizio. Se non
  conosci il mercato, chiedi una cifra al cliente. `[inferito: Matteo ha sostituito gli
  importi di esempio di un brief, 2026-11-14; il motivo non e' scritto, da
  confermare con lui]`

---

## Tabella 1 - Hooks

Colonne: **Module | Cosa devi dire | Cosa far vedere | Note per Editor**

- **Module:** numero dell'hook e etichetta, scritti senza spazi con `_` in mezzo e
  l'etichetta in camelCase: `Hook1_proprietarioStanco`. L'etichetta dice il criterio
  con cui si differenziano gli hook di quel brief. `[dichiarato: Matteo,
  2026-11-20]`
  - Hook pensati per cluster di pubblico: l'etichetta nomina il cluster.
    `Hook1_proprietarioStanco`, `Hook2_proprietarioConPropertyManager`.
  - Hook basati su livelli di consapevolezza: l'etichetta nomina il livello.
    `Hook1_problemAware`, `Hook2_solutionAware`, `Hook3_productAware`. I livelli
    sono quelli di `01-hook-system.md` (unaware, problemAware, solutionAware,
    productAware, mostAware).
  - `Hook1_proprietarioStanco` e' la forma preferibile. `Hook 1` senza etichetta resta
    accettato ma non e' preferibile, e il linter lo segnala con un avviso.
    `Hook 1 - proprietario stanco` non e' piu' accettato. `[dichiarato: Matteo,
    2026-11-20]`
- **Cosa devi dire:** il parlato dell'hook (script, non testo a schermo).
- **Cosa far vedere:** indicazione visiva per il creator (vedi regole sotto).
  Puo' essere vuota se coincide con quanto ovvio dal parlato.
- **Note per Editor:** qui va **sempre** il testo on-screen dell'hook, con la
  dicitura `Testo on-screen:`, piu' eventuali indicazioni di editing (vedi
  regole). Esempi visti: `Testo on-screen (IG response): "Non sapevo di poter
  risparmiare cosi' tante tasse sul mio affitto breve"`, `Testo su sfondo: "Stai
  pagando il 20-30% al tuo property manager?"`.

### Righe di ricombinazione ("per editor")

> **Nota (correzione vs variante).** Se uno dei 3 hook base non aggancia bene il
> Body 1, il taglio va scritto in "Note per Editor" della **sua stessa riga**
> (correzione di aggancio, vedi `01-hook-system.md` §8a). Le righe Hook 4/5/6
> servono solo per **varianti creative aggiuntive**, non per rimediare a hook
> mal costruiti.

Dopo gli hook reali, puoi aggiungere righe che descrivono **varianti di montaggio**
combinando un hook con un pezzo di body. Servono all'editor per assemblare
creative diverse dallo stesso materiale.

Ogni riga si nomina come descritto in "Formattazione delle celle": `Hook4_problemAware
(per editor)`. Gli esempi qui sotto usano la forma vecchia, ancora accettata.

- `Hook 4 (per editor)` con contenuto `Body 1` = variante che usa quel blocco.
- `Hook 5 (per editor)` con contenuto `Hook 1 + parti da body 3`.
- `Hook 6 (per editor)` con contenuto `Hook 2 -> body 4`.

Regola di notazione (vedi anche `01-hook-system.md`, sez. 8):
- Un solo blocco eliminato: indica il blocco e da dove partire (`parti da body 1`).
- Piu' di 2/3 blocchi eliminati: elenca la sequenza dei blocchi, uno per riga.

---

## Tabella 2 - Scene Script (il body)

Colonne: **Module | Selling Block | Cosa devi dire | Cosa far vedere | Note per Editor**

- **Module:** `Body 1`, `Body 2`, ... e infine `CTA`.
- **Selling Block:** uno o piu' tag dalla libreria sotto (in Notion sono tag
  colorati). Un blocco puo' avere piu' tag (es. `Showcase` + `Handle objection`).
- **Cosa devi dire:** il parlato di quel blocco.
- **Cosa far vedere:** indicazione visiva per il creator (regole sotto).
- **Note per Editor:** presente **solo quando serve**. Contiene testo on-screen
  (`Testo on-screen: ...`) per evidenziare un problema/rischio/beneficio/feature,
  ed eventuali indicazioni di editing (sfx, layout, grafiche).

> La colonna "Note per Editor" nel body non e' obbligatoria riga per riga: si usa
> nei punti dove un testo a schermo o un'istruzione di montaggio aggiunge valore.

---

## Tabella 3 - Broll Shots / Contenuti (solo su richiesta)

Colonne: **Clip | Funzione narrativa | Indicazioni per il creator**

- **Clip:** nome file obbligatorio per l'export del creator.
- **Funzione narrativa:** problema, agitazione, meccanismo, beneficio, prova,
  risultato o altra funzione svolta dalla clip nello script.
- **Indicazioni per il creator:** descrizione concreta della clip da registrare.

Se la clip proviene da `b-roll-library.md`, conserva il suo naming. Non
esportare versione AI, evidenza o possibili riutilizzi.

Si popola solo quando l'utente la richiede, in una di due modalita' (vedi
`06-broll-generation.md`):
1. indicazioni semplici per il creator, oppure
2. prompt specifici per generare i B-roll con l'AI.

---

## Cosa far vedere: regole (indicazioni visive per il creator)

Il "cosa far vedere" puo' essere: una **clip B-roll** da registrare a parte
(silenziosa, che aggancerete in editing) oppure **movenze/gesti/contesto** da
applicare durante il parlato. In entrambi i casi:

- Scrivi direttamente soggetto, gesto e contesto. Non usare il prefisso
  `Camera:`: aggiunge rumore e puo' essere scambiato per un'indicazione del
  luogo. Esempio: `Due speaker ai microfoni. B risponde con aria serissima.`
- Se la clip va registrata a parte, silenziosa, scrivi `Clip a parte:` all'inizio
  della cella. Se e' un gesto o una movenza da fare mentre parla, non scrivere
  nessuna etichetta. `[dichiarato: Matteo, 2026-12-17]`
- Non forzare un B-roll per ogni blocco. La densita dipende dal format secondo
  `references/05-format-selector.md` e `references/06-broll-generation.md`.
- Nei format raw, piu blocchi consecutivi possono restare in camera. Nei format
  costruiti, usa B-roll solo quando aggiunge una funzione narrativa.

- Semplici da capire per una persona poco scolarizzata: cosa deve fare, come, in
  che contesto.
- **Non sono indicazioni di editing.** Non spieghi come le clip si legano tra
  loro. Dai solo indicazioni al creator/attore per un output il piu' vicino
  possibile a cio' che vuoi comunicare.
- Spiegate brevemente.
- **Meno testo e' meglio, piu' chiaro e' meglio.** La cella e' gia' scritta per
  il creator: scrivi l'azione e non chi la compie. "Tiene il biberon con la
  mano sinistra", non "Il creator tiene il biberon con la mano sinistra".
  Niente "il creator fa", "il creator deve", "si richiede che".
  `[dichiarato: Matteo, 2026-12-17]` Regola generale: 19 di
  `docs/anti-ai-slop-writing-standard.md` nel Brain.
- **Un luogo per blocco.** Al creator puoi chiedere una o due mini clip nello
  stesso luogo. Non chiedere mai, nello stesso blocco, riprese in due luoghi
  diversi. Se servono altre scene, raccoglile in `B-roll utili extra` alla fine
  del brief. Questo limite non vale per B-roll generati con AI.
- **Scene verosimili per il target.** Luogo, ora, oggetti, persone e gesti sono
  quelli della buyer persona nella situazione trigger della ricerca, non quelli
  di una pubblicita'. Se la ricerca non li descrive, non li inventi: lo scrivi
  nella nota interna e Matteo decide (`references/02-writing-principles.md`
  principio 31) `[dichiarato: Matteo, 2026-12-17]`.
- Tutto realizzabile da una persona normale, senza budget, con doti di recitazione
  e materiali quotidiani presenti in tutte le case del target (oltre a prodotto e
  props specifici forniti dal brand). Luoghi comuni e raggiungibili: auto, parco,
  supermercato, una o piu' stanze di casa. Mai studi o set cinematografici.

### Props per prove visive e metafore

`[dichiarato: Matteo, 2026-11-14]` Quando una prova o metafora richiede oggetti
di scena, il default sono oggetti d'uso comune, facili da reperire e da preparare
da chi registra. Esempi: bicchieri, acqua, monete o banconote, carta, penna,
matita, post-it. Il cibo, per esempio poca frutta, si usa solo se aggiunge
chiarezza e la quantita' evita sprechi inutili. Un set piu' elaborato e'
ammesso quando Matteo lo chiede esplicitamente o fornisce gli oggetti.

- Nella testata `Props` nomina gli oggetti esatti e la quantita'. Evita parole
  generiche come `card`, `elementi` o `materiali` se chi registra dovrebbe
  indovinare cosa comprare o costruire.
- In `Cosa far vedere` descrivi il gesto concreto e il significato di ogni
  oggetto. Esempio: `Versa cinque misurini d'acqua nel primo bicchiere: ogni
  versata rappresenta una camera venduta`.
- Controlla che la metafora resti leggibile senza audio e che il confronto sia
  fisicamente coerente (bicchieri della stessa misura, stesso misurino, livelli
  che corrispondono ai dati). Se servono cifre, scrivile su post-it o affidale
  all'editor; non costruire un prop complesso solo per mostrarle.
- Chiedi al creator solo il raw e i gesti che puo' riprendere nel suo set.
  Overlay, totali, etichette animate e confronti numerici si assegnano
  all'editor nelle `Note per Editor`.
- `[dichiarato: Matteo, 2026-11-19]` Se i props sono una lavagna, dei fogli o uno
  schema da scrivere a mano, la sezione `Props` apre con un'immagine di esempio:
  una lavagna per schema, nero per cio' che e' pronto prima della take, rosso e
  verde per cio' che si aggiunge in camera. Sotto, una azione per riga. Non
  ripetere qui cio' che sta gia' in `Da fornire al team`.

### Cosa NON va in "Cosa far vedere"

Non vanno qui: grafiche animate, motion graphics, testi che compaiono a
schermo, split screen, transizioni, sfx, layout di editing, timing di post.
Tutto questo e' lavoro dell'editor, va in **"Note per Editor"**.

Regola pratica: **se non lo puo' fare il creator con la sua camera in quel
momento, non e' "Cosa far vedere"**.

### Cosa NON va in "Note per Editor" (`dichiarato: Matteo, 2026-11-20`)

`Note per Editor` contiene solo azioni in post: selezione e montaggio delle
clip, testo on-screen, sound design, grafica, transizioni, crop, timing. Tutto
cio' che il creator deve predisporre o registrare (luce, velocita' del gesto,
inquadratura, ambiente, setting) va in `Cosa far vedere`, anche se una riga
sembra "tecnica". La cella editor puo' restare vuota: una riga senza lavoro in
post non richiede una nota solo per riempirla.

Esempio. `Riprendi una mano che applica il prodotto, con luce calda e gesto
lento` va in `Cosa far vedere`. `Abbina questa clip a una macro precedente con
uno stacco netto` va in `Note per Editor`.

Anche le note per l'editor sono corte e schematiche, a capo dopo ogni frase
(`[dichiarato: Matteo, 2026-11-20]`, regola completa in "Formattazione delle
celle").

Base: proposta del 2026-10-22 emersa lavorando su un brief video di un cliente
(regola vincolante dei due ruoli), confermata da Matteo il 2026-11-20. Non e' ancora un controllo del linter: da
confermare con Matteo se serve un controllo automatico su luce, inquadratura e
setting nella colonna editor.

Esempi:

| Elemento | Dove va | Perche' |
|---|---|---|
| Creator indica una lavagna con due colonne scritte a mano | Cosa far vedere | Lo fa il creator in ripresa |
| Barra animata che cresce da "3%" a "15,5%" a lato dello schermo | Note per Editor | E' motion graphic in post |
| Screenshot mostrato sul laptop del creator (schermo acceso in ripresa) | Cosa far vedere | Il laptop c'e' sul set |
| Screenshot messo in overlay dall'editor sopra la clip | Note per Editor | E' composizione in post |
| Creator scrive numeri a mano su un blocco, zoom sui numeri | Cosa far vedere | Ripresa reale, lo zoom e' movimento camera |
| Numeri che pulsano in bold on-screen | Note per Editor | E' motion in post |
| Il presenter si ferma un beat sui riquadri, cerchia un punto sulla lavagna | Cosa far vedere | Lo fa chi recita in ripresa, anche se sembra un tempo di montaggio |

---

## Note per Editor: regole (sono un'altra cosa)

Le note per l'editor sono **diverse** dalle indicazioni visive per il creator.
L'editor e' una persona diversa dal creator. Le note lo aiutano a migliorare
l'editing in post-produzione: sfx, layout di schermo, testi on-screen, stile
grafico.

- Massima precisione con il minimo testo necessario.
- Ordine consigliato quando serve: **Visual / B-roll > Text overlay > Motion >
  Timing > Transition.**
- Non descrivere cinematograficamente ogni secondo se non serve.
- Quando il format usa un dispositivo visivo ricorrente (per esempio una chat
  ricreata durante un dialogo), descrivi la regola una volta e indica dove
  cambia o termina. Specifica se l'audio della battuta successiva anticipa il
  taglio, senza duplicare l'istruzione in ogni riga.
- Per screenshot, notifiche e schermate di prodotto, separa la ripresa del
  creator dall'overlay dell'editor. Nomina l'asset da ricevere, chi lo fornisce
  e se serve una versione reale e aggiornata. Non rappresentare come interfaccia
  autentica una schermata ancora ipotetica.
- Se la gag dipende da un silenzio o da una reazione, segnala il beat: il ritmo
  veloce non richiede di eliminare ogni pausa.

### Pattern per l'editor: overlay stack (una prova visiva per frase)

> **Provenienza.** Osservato a fotogrammi su un ad pubblico con creator in cucina
> `[verificato: fotogrammi dell'ad, 2026-11-12]`. Aggiunto alla skill da Matteo
> `[dichiarato: Matteo, 2026-11-12]`. I tempi dipendono dal ritmo del parlato, non
> sono una quota.

Si usa nei format con creator in camera che parla (Educational, UGC) quando ogni
frase ha qualcosa da mostrare. Va sempre in "Note per Editor", mai in "Cosa far
vedere": il creator gira solo parlato e gesto d'uso, le immagini vengono da
libreria, stock o AI.

- **Segni.** Ogni segno compare come immagine in un angolo, sulla parola che lo
  dice, e resta a schermo. Al terzo segno ne sono visibili tre. Spariscono al
  cambio di sezione.
- **Cambio di inquadratura a ogni sezione** (segni, causa, prodotto, prova): zoom
  o angolo diverso. Rompe la monotonia ogni 8-10 secondi circa.
- **La causa si visualizza**, non solo si dice: sequenza di immagini che mostra
  la progressione, oppure zoom con cerchio sul dettaglio.
- **Il prodotto passa a tutto schermo** per 5-6 secondi sul gesto d'uso. Il
  creator esce di scena.
- **La prova** (premio, badge, recensioni con fonte) compare in overlay sopra il
  creator.
- **Sottotitoli** a una-tre parole per volta, in maiuscolo, al centro.
- **Test sound-off:** senza audio la sequenza delle immagini racconta comunque i
  tre segni.

---

## Comprensibilita' istruzioni produttive

Le colonne "Cosa far vedere" e "Note per Editor" sono lette da creator e editor,
non da strategist. Devono essere comprensibili al primo passaggio, senza
interpretazione.

### Regole

- **Una azione per frase.** Ogni frase contiene un solo soggetto e un solo verbo
  imperativo o descrittivo. Se servono due azioni, due frasi.
- **Zero pronomi vaghi.** Mai "questo", "quello", "cio'" senza referente
  esplicito nella stessa frase. Riformula con il sostantivo.
- **Zero acronimi senza definizione.** La prima occorrenza di un acronimo non
  standard (fuori da CTA, UGC, B-roll, VO) va scritta per esteso.
- **Dire cosa fare, non cosa non fare.** Istruzioni positive: "Inquadra il
  prodotto da vicino", non "Non inquadrare da lontano".
- **Niente catene di subordinate.** Massimo una subordinata per frase. Se la
  frase ha bisogno di due "che" o due "quando", spezzala.
- **Verbi concreti.** "Mostra", "Inquadra", "Tiene in mano", "Scrivi a schermo".
  Mai "Comunica l'idea di", "Evoca il concetto di", "Rappresenta".

### Target di leggibilita'

Indice Flesch-Vacca (adattamento italiano del Flesch Reading Ease) tra **60 e
90** sulle celle "Cosa far vedere" e "Note per Editor". Sotto 60 = troppo
complesso per il creator medio. Sopra 90 = probabilmente troppo scarno (manca
informazione).

| Fascia | Significato | Azione |
|---|---|---|
| 90-100 | Elementare | Verifica che l'istruzione sia completa |
| 60-90 | **Target operativo** | OK |
| < 60 | Troppo complesso | Riscrivi: spezza frasi, semplifica vocabolario |

---

## Libreria Selling Block

Tag operativi da usare nella colonna "Selling Block". Questa libreria e'
**compilata dai tuoi materiali** (guida 5.5, tag dei tuoi Notion, e
`formattazione ads`) ed e' **estendibile**: aggiungi o rinomina i tag quando
serve, questo file e' il punto unico dove aggiornarli.

**Apertura / identificazione**
- `Problem` - nomina il problema con linguaggio del cliente
- `Human Entry` - hook narrativo, nomina una persona e un conflitto reale
- `Relatable Struggle` - accumulo di micro-frustrazioni ("sono io")
- `Agitation` - amplifica il peso del problema (tempo, stress, famiglia, soldi)
- `Villain` - nomina il nemico comune: la soluzione, la routine, l'oggetto,
  il comportamento o la credenza che causa il problema. Deve essere
  relatable e provato, non un pain astratto. Fonte: `{prodotto}-villain.md`
  del brand (vedi `00-brand-lookup.md` e step 2e del workflow)

**Ponte / soluzione**
- `Discredit Alternative` - screditare la soluzione standard / vecchio modo
- `Bridge / Discovery` - introduce la possibilita' di soluzione senza vendere
- `Solution` - il prodotto entra come scoperta, non come pitch

**Prodotto / meccanismo**
- `Unique` / `Unique Mechanism` - perche' e' diverso da tutte le alternative
- `Showcase` - mostra il prodotto in azione
- `Feature` - una caratteristica concreta
- `Benefit` / `Benefit Translation` - traduce la feature in vita migliore

**Obiezioni / prova**
- `Handle objection` - anticipa e neutralizza un'obiezione
- `Skeptical Dialogue` - dialogo scettico (adatto a 2 attori)
- `Proof of Result` / `increase % achievement` - risultato specifico, dato o %
- `Increase perceived value` - alza il valore percepito

**Chiusura**
- `Verbalized Desire` - lo spettatore verbalizza il desiderio
- `CTA` / `Low-Friction CTA` - azione chiara, attrito ridotto, curiosity
  continuation quando adatta

**Tag dei Notion di Matteo che mancavano qui**
`[verificato: i nomi dallo schema dei Notion dei brief 2025, 2026-12-02; le
definizioni sono proposta di Claude, da correggere]`
- `Educate` - insegna un fatto o un concetto prima di vendere
- `Explanation` - spiega come funziona, in passi
- `Desired Outcome` - descrive la vita dopo il prodotto
- `Social proof` - numeri e persone che hanno gia' scelto
- `Authority` - fonte esperta o riconosciuta
- `Testimonial` - la voce di chi ha usato il prodotto
- `Humor` - una battuta o una situazione comica regge il blocco
- `intrigue` - apre un'attesa che si chiude piu' avanti
- `Small Blemish` - ammette un piccolo difetto per essere credibile
- `Reduce perceived Cost` - rende il prezzo piccolo (costo al giorno, confronto)
- `Urgency` e `Scarcity` - tempo limitato, quantita' limitata
- `Offer` - l'offerta concreta
- `Guarantee` - rimborso, prova o garanzia
- Nei Notion `Agitate` e' il nome di `Agitation`, e `Product/Solution` e'
  `Solution` nei brief piu' vecchi. Nella tabella si scrive il nome Notion.

> Nota sui due sistemi di naming. La guida descrive 10 selling block concettuali
> (Human Entry, Relatable Struggle, Agitation Without Selling, Bridge/Discovery,
> Skeptical Dialogue, Unique Mechanism, Benefit Translation, Verbalized Desire,
> Proof of Result, Low-Friction CTA). Nei tuoi Notion usi tag operativi piu'
> granulari (Problem, Discredit Alternative, Solution, Showcase, Handle
> objection, Benefit, Feature, Unique, increase % achievement, Increase perceived
> value). Nella tabella vanno i **tag operativi**; i 10 blocchi concettuali
> restano la logica sottostante (approfondimento in `formats-guide.md`, sez 5.5).

---

## Override di formattazione per-format

Alcuni format richiedono una formattazione diversa o piu' semplice del default a
3 tabelle. Meccanismo: il file del format in `references/formats-guide.md` (o una
nota dedicata) puo' dichiarare un blocco `Regole di formattazione specifiche` che
sovrascrive questo contratto per quel format. Se presente, quelle regole vincono.

> Stato attuale: nessun override definito. Verranno aggiunti quando indicherai
> quali format li richiedono e come.

---

*Skill di Matteo Landi. LinkedIn: https://www.linkedin.com/in/matteolandidigital/*
