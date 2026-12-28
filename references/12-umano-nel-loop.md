# 12 - Umano nel loop: due fermate obbligatorie

La skill non ideela tutto da sola. Prima di scrivere, Matteo sceglie angolo,
idea, format e struttura. Prima di compilare, Matteo approva lo script in chat.
Le due fermate valgono sempre e un "scegli tu" nella richiesta non le salta
`[dichiarato: Matteo, 2026-12-17]`.

Marche usate in questo file: `dichiarato` per le parole di Matteo con la data,
`inferito` per ciò che si ricava da altri suoi materiali con la base citata,
`proposta di Claude` per le scelte di dettaglio senza base nei suoi materiali.
Le proposte restano tali finché Matteo non le conferma.

---

## Quando scattano

| Richiesta | Fermata 1 (scelta) | Fermata 2 (bozza in chat) |
|---|---|---|
| Generica: né angolo né idea né format | Sì, tutte le domande | Sì |
| Ha l'angolo o l'idea, manca il format | Sì, solo format e struttura | Sì |
| Ha il format, mancano angolo e idea | Sì, solo angolo e idea | Sì |
| Ha angolo, idea e format | No, si controlla la coerenza con mappa e guardrail | Sì |
| Riscrittura di uno script esistente | No, angolo e format sono nello script | Sì |
| Varianti, adattamenti, traduzione EN US | No, si parte dallo script e dalle scelte già fatte | Sì, per ogni parlato nuovo o cambiato |
| Compilazione di uno script già approvato in chat | No | No, il sì c'è già |
| Libreria B-roll standard (`build-broll-library`) | No | No |

Le ultime quattro righe sono `proposta di Claude`: Matteo ha fissato le due
fermate per lo script nuovo, i casi limite li ho decisi io. La fermata con
"scegli tu" è invece confermata `[dichiarato: Matteo, 2026-12-28]`.

---

## Fermata 1: scelta di angolo, idea, format e struttura

La scheda di scelta arriva in chat e la risposta di Matteo sblocca la scrittura.
Prima di prepararla leggi brand-context e ricerca come da `00-brand-lookup.md`:
le opzioni vengono dai file, non dalla tua testa.

### Cosa chiedere, in quest'ordine

1. Quale angolo vuoi sviluppare?
2. Hai già un'idea o un concetto in mente per questo angolo?
3. Con quale format lo giriamo?
4. Quale struttura di storytelling seguiamo? La domanda arriva dopo la risposta
   sul format, e solo se il file del format ne offre più d'una (Mashup ne ha 5,
   Educational VSL ne ha 4). Con una sola struttura la dichiari nella bozza senza
   chiedere.

Una domanda per frase. Ogni domanda sta nel punto della scheda in cui compaiono
le sue opzioni, non in un elenco in fondo. Se manca anche la buyer persona, la
lingua o un dato del prodotto, lo chiedi con la regola "Se mancano
informazioni" di `SKILL.md`, una domanda alla volta.

Per "struttura di storytelling" la skill usa le strutture che i file in
`references/formats/` elencano per ogni format. PAS, AIDA e prima-dopo-ponte non
si aggiungono `[dichiarato: Matteo, 2026-12-28]`.

### Da dove arrivano le opzioni

Da 3 a 5 opzioni per domanda, scelte per varietà di pain, momento di scelta e
awareness e non le prime della lista `[proposta di Claude]`. Ogni opzione ha un
ID, una riga che dice cos'è e la sua fonte.

Per angolo e idea:

- **Angoli** della mappa `_creative-translation.md` e di `{prodotto}-angle-bank.md`
  (o `angle-bank.md` se il brand ha un solo prodotto), con lo stato: da testare,
  validato, ha funzionato. Ogni angolo dice anche chi e' la persona e in quale
  situazione trigger si trova, come scritto nella ricerca, cosi' Matteo sceglie
  sapendo di quale scena si parla `[proposta di Claude]`.
- **Pain point** della ricerca, con il loro ID (`pain-01` e simili).
- **Hook già fatti**: gli hook candidati della mappa e quelli di
  `brand-context/ads-performance.md`.
- **Frasi di recensioni**: le frasi `frase-` e `fonte-` di
  `_voice-of-customer-analysis.md` e `verbatim.md`, citate come sono, con ID e
  link. Servono da punto di partenza, non diventano un hook già scritto.
- **Credenze** e altri ID parlanti della ricerca, se pertinenti.

Per il format:

- I format della mappa di `05-format-selector.md` che reggono awareness,
  obiettivo e producibilità di quel caso. Per ognuno: chi interpreta, costo e
  durata come scritti nella mappa.
- I format marcati "proposta" o con criteri "da definire con Matteo" (Yapper Ad,
  AI Animation, Song Ads) compaiono solo con quella marca. Non Narrated Ads non
  ha un file e non si offre.

Per la struttura: le strutture del format scelto, ognuna con una riga sul
percorso (per esempio "3 segni, non è normale, vera causa, prodotto").

### Consiglio e libertà di risposta

- Puoi segnare una sola opzione per domanda con "consiglio" e il motivo in una
  riga. Resta una raccomandazione: la scelta è di Matteo `[proposta di Claude]`.
- Ogni domanda lascia aperta l'ultima via: "oppure scrivimi un'altra idea".
  Una risposta fuori elenco vale come scelta, la scrivi `dichiarato: Matteo` con
  la data e non la pieghi a un'opzione `[dichiarato: Matteo, 2026-12-17]`.
- Se la risposta di Matteo scontra con ricerca, claim o guardrail, lo dici in una
  riga e chiedi se procedere. Non la cambi da solo.
- Se Matteo scrive "scegli tu", prepari la scheda con un consiglio su ogni
  domanda e aspetti il sì `[dichiarato: Matteo, 2026-12-28]`. Questa regola sostituisce
  quella precedente, per cui con la scelta delegata si procedeva da soli.

### Esempio di scheda

Illustrativo, con ID e dati inventati.

```
Mi mancano angolo, idea e format. Ti propongo le opzioni dalla ricerca.

Angolo
a. angolo-03, "il caffè non basta più": momento di scelta, problem aware, persona e momento: la mattina prima di uscire (consiglio: ha 6 frasi di recensione e una prova)
b. pain-02, "alle dieci sono già stanca": dalle recensioni, frase-14 e frase-22
c. hook della vincente del 2026-10: "Ho tolto il terzo caffè", ha funzionato
d. angolo-07, "la sera prima": da testare

Quale angolo vuoi sviluppare?
Hai già un'idea o un concetto in mente? Se sì scrivimelo, anche fuori da questa lista.

Format
a. UGC Tradizionale: 1 creator, 30-60 s, 50-200 EUR
b. Story UGC: 1 creator, 45-90 s, 100-300 EUR
c. Educational VSL: voce narrante, 90-180 s, 200-1000 EUR

Con quale format lo giriamo?
```

---

## Fermata 2: script in chat prima di compilare

Lo script esce prima in chat, e solo con il sì di Matteo si compila il resto
`[dichiarato: Matteo, 2026-12-17]`.

### Cosa entra nella bozza

- Una testata di una riga: angolo, idea, format, struttura, chi parla, lingua,
  persona e situazione trigger.
- I 3 hook e i 2 hook corti. Per ognuno: il nome del Module, una riga con l'idea
  dell'apertura, il parlato, e l'ID della fonte con lo stato del claim quando
  c'è `[proposta di Claude: l'ID serve a Matteo per controllare da dove viene
  la frase]`. Se l'idea è una scena, la riga dice in quale situazione trigger
  si svolge e da quale fonte viene.
- Il body, blocco per blocco: nome del selling block e parlato. Poi la CTA.

### Cosa resta fuori fino al sì

Cosa far vedere, Note per Editor con il testo on-screen, B-roll, ricombinazioni
per l'editor, ricevute dei gate, scheda Notion. Niente file: la bozza vive in
chat, come per ogni testo ancora da decidere. Questa riga vale anche per i file
dei clienti.

Il testo on-screen degli hook arriva dopo il sì sullo script `[dichiarato: Matteo,
2026-12-28]`. Se la bozza dipende da un on-screen preciso, scrivilo
nella riga d'idea dell'hook.

### Forma della bozza

Titoli brevi, una riga per frase di parlato. Niente tabelle con le colonne del
contratto e niente intestazioni "Tabella 1" o "Module | Cosa devi dire": sono i
segnali con cui lo Stop hook `.claude/hooks/gate-check.py` riconosce un brief
consegnato e chiede le ricevute, che qui non ci sono ancora.

### Controlli prima di mostrarla

Il parlato che Matteo approva deve essere già pulito, così dopo il sì non si
riscrive `[proposta di Claude]`:

1. Lettura ad alta voce di ogni blocco, una volta sola
   (`10-parlato-ritmo-e-ponti.md` R10), e passata di `11-italiano-parlato.md`
   per l'italiano.
2. `python3 scripts/voice-lint.py <file temporaneo>`: scrivi la bozza in un file
   temporaneo fuori dalle cartelle del progetto, lo usi per il linter e non lo
   consegni.
3. Controllo fact vs flavor a mano, con la regola di `07-review-gates.md` Gate 4:
   `grounding-check.py` legge solo le righe delle tabelle e sulla bozza non
   analizza nulla, quindi non lo si usa qui.
4. Controllo di realismo, scena per scena, col test del principio 31 di
   `02-writing-principles.md`: persona, luogo, ora, oggetti e reazioni stanno
   nella ricerca. Le scene senza fonte portano la marca "proposta, senza fonte
   nella ricerca" e Matteo le vede nella bozza `[dichiarato: Matteo, 2026-12-17]`.
5. Per uno script completo, la review dell'esperto di vendita
   (`14-review-esperto-vendita.md`, in BOZZA). Il report va in chat sotto la bozza e
   Matteo sceglie quali proposte accettare `[dichiarato: Matteo, 2026-12-22]`.

I reviewer Voice e Grounding e i linter di Format e Hook girano dopo la compilazione,
nella catena di `07-review-gates.md`.

### Risposta di Matteo

- **Sì esplicito** ("ok", "approvato", "vai"): si compila. Il silenzio non vale
  come sì.
- **Sì parziale** ("hook 1 e 3 ok, il 2 da rifare"): approva solo ciò che
  nomina. Rifai le parti non approvate e le rimostri.
- **Correzioni**: applicale e rimostra in chat i blocchi toccati. Se la correzione
  cambia la continuità col blocco vicino, rimostra anche quello.
- Se Matteo vuole compilare solo una parte (per esempio il body), lo dice lui.

### Dopo il sì

1. Il parlato approvato è fermo. Si aggiungono Cosa far vedere, Note per Editor
   con il testo on-screen, ricombinazioni, B-roll se richiesto, secondo
   `03-output-contract.md`.
2. Si compila la scheda Notion con la procedura di `03-output-contract.md`, solo
   ora.
3. Gira la catena dei 4 gate di `07-review-gates.md`.
4. Se un gate chiede di cambiare una riga di parlato approvata, mostri a Matteo
   la riga com'era e com'è diventata e aspetti il sì. Le correzioni che non cambiano parole
   (punteggiatura, un trattino lungo) non chiedono conferma.
   `[proposta di Claude]`
5. Il testo on-screen, le note visive e le note per l'editor si possono ancora
   correggere senza chiedere, perché non sono parlato approvato. Restano
   soggette al principio 31: nessuna scena irrealistica per il target.

### Registro delle scelte

Nella nota interna di provenienza del brief scrivi: ID dell'opzione scelta o
"idea di Matteo", format, struttura, data della scelta e data dell'approvazione
della bozza. Così chi legge il brief dopo vede cosa ha deciso Matteo e cosa ha
proposto la skill.

---

*Skill di Matteo Landi. LinkedIn: https://www.linkedin.com/in/matteolandidigital/*
