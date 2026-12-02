# 00 - Brand Lookup

Come la skill trova e usa la knowledge di brand per adattare linguaggio,
posizionamento e angoli al target. Il linguaggio dell'audience (verbatim) e' la
fonte primaria per hook, pain, obiezioni, desideri, claim e vocabolario.

---

## Struttura cartelle di brand

```
brand-context/
├── _manifest.md              indice: brand, mono/multi-prodotto, file presenti
├── brand-visual-dna.md       guidelines visive (font, colori, abbinamenti)
├── positioning.md            posizionamento a livello brand
├── buyer-personas.md         persona a livello brand
├── tone-of-voice.md          tono di voce, guardrail comunicativi
├── verbatim.md               linguaggio reale di clienti/audience
├── learnings.md              apprendimenti nel tempo (schema sotto)
├── resources.md              fonti
├── prodotto-spiegato-semplice.md  brief creator finale (solo mono-prodotto)
├── b-roll-library.md         footage library standard (solo mono-prodotto)
├── brief-creators-freestyle.md  derivato creator con B-roll prioritari
├── angle-bank.md             solo se azienda mono-prodotto (altrimenti nel prodotto)
└── products/
    └── {prodotto}/
        ├── {prodotto}-positioning.md
        ├── {prodotto}-buyer-personas.md
        ├── {prodotto}-verbatim.md
        ├── {prodotto}-learnings.md
        ├── prodotto-spiegato-semplice.md
        ├── b-roll-library.md
        ├── brief-creators-freestyle.md
        └── {prodotto}-angle-bank.md    banca angoli, specifica per prodotto
```

Convenzione nomi: minuscolo, trattini, niente spazi. Rende affidabile il lookup.

> **angle-bank.** Genera angoli per un prodotto specifico, quindi vive nella
> cartella prodotto. Sta a livello brand solo se l'azienda e' mono-prodotto.

---

## `_manifest.md` (indice del brand)

Dichiara cosa esiste, cosi' il lookup e' deterministico e la skill e' portabile
(su LLM senza filesystem, incolli il manifest piu' i file che ti servono).

Schema:

```markdown
# Manifest - {Nome Brand}

- Brand: {nome}
- Tipo: mono-prodotto | multi-prodotto
- Lingua principale: it | en-US
- Prodotti: {prodotto-1}, {prodotto-2}, ...

## File a livello brand
- positioning.md
- buyer-personas.md
- tone-of-voice.md
- verbatim.md
- brand-visual-dna.md
- learnings.md
- resources.md
- angle-bank.md            (presente solo se mono-prodotto)

## File per prodotto (products/{prodotto}/)
- {prodotto}-positioning.md
- {prodotto}-buyer-personas.md
- {prodotto}-verbatim.md
- {prodotto}-learnings.md
- {prodotto}-angle-bank.md
```

---

## Protocollo di lookup

1. **Con filesystem (project Claude o cartella locale/Git):** leggi `_manifest.md`
   se presente; altrimenti cerca i file per nome secondo la convenzione sopra.
2. **Senza filesystem (ChatGPT/Gemini/Custom GPT):** usa il manifest e i file che
   l'utente ha incollato nel contesto.
3. **Multi-prodotto:** identifica il prodotto in oggetto e carica i suoi file.
4. **Se un file necessario non c'e':** non inventare. Chiedi all'utente il dato
   mancante (persona, positioning, verbatim, angle) prima di procedere.

---

## Regola di precedenza: prodotto > brand

Se esiste il file a livello prodotto, quello **vince** per quel prodotto; il file
a livello brand riempie i vuoti. Esempio: se c'e' `{prodotto}-positioning.md`,
usa quello per il positioning; usa `positioning.md` brand per cio' che manca.

---

## Uso dei file nello script

- **verbatim.md:** fonte primaria del linguaggio e unico file delle parole dei
  clienti, diviso per tema con la fonte accanto; ogni ricerca ci aggiunge i
  verbatim qualitativi nuovi `[dichiarato: Matteo, 2026-12-02]`. Prima di
  inventare una frase, controlla se il target l'ha gia' detta meglio.
- **buyer-personas.md:** definisce WHO e awareness per gli hook.
- **root-cause.md:** meccanismo fisiologico/di mercato dietro il problema.
  Fonte primaria per i blocchi Unique Mechanism. **Non usarlo da solo**: la
  catena causale dice cosa succede biologicamente, ma non dice quale
  conseguenza pesa di piu' per l'audience. Incrocia sempre con i ganci
  narrativi e le obiezioni di `buyer-personas.md` prima di decidere quale
  conseguenza portare in primo piano nella battuta (es. il danno biologico in
  se', oppure una conseguenza pratica come "risultato sprecato se lo usi
  poco", se quest'ultima e' il gancio che la persona valorizza di piu').
- **positioning.md:** claim, meccanismo unico, differenziatori per il body.
- **tone-of-voice.md:** registro e guardrail; vince sui default stilistici in caso
  di conflitto.
- **brand-visual-dna.md:** guida le indicazioni visive e (se generi B-roll AI) lo
  stile.
- **angle-bank.md:** angoli gia' validati da cui partire.
- **ads-performance.md:** creatività e risultati comunicati da Matteo, con
  contesto, ID dell'angolo e file originali in `sources/ads-performance/`.
  Leggilo prima di scegliere come riusare un messaggio che ha funzionato.
- **Ultimo `_creative-translation.md` pertinente in `outputs/research/`:**
  mappa estesa di angoli, hook e snippet candidati, con fonti, limiti e prove.
  E' l'handoff creativo della ricerca datata; l'angle bank dice quali angoli
  sono stati approvati o testati. Se divergono, segnala la differenza. Adatta
  le aperture al linguaggio video senza cambiare il senso dei claim.
- **Ultimo `_voice-of-customer-analysis.md` pertinente in `outputs/research/`:**
  temi e frasi originali delle persone, gia' scelti fra recensioni, forum,
  Reddit e commenti. Leggi "Frasi utili per la scrittura" (le frasi scelte per
  le ads) prima di scrivere hook e body; tutte le altre parole del target
  stanno in `verbatim.md`; i report per fonte restano il dettaglio da aprire solo se una
  frase va verificata `[dichiarato: Matteo, 2026-12-02]`.
- **prodotto-spiegato-semplice.md:** snapshot creator-ready generato solo dopo
  che ricerca e brand context sono completi. Se presente, usalo come indice
  rapido dei fatti prodotto; i file sorgente restano canonici in caso di
  conflitto.
- **b-roll-library.md:** banca interna di scene standard, indipendente dal
  concept. Nel singolo brief seleziona solo le righe pertinenti e passa al
  creator naming da usare in export, funzione narrativa e indicazioni
  operative. Versione AI, evidenze e riutilizzi restano interni.
- **brief-creators-freestyle.md:** derivato non canonico generato via script da
  prodotto semplice e library. Usalo come deliverable generale per creator,
  non come fonte per riscrivere dati prodotto o strategia.

---

## `learnings.md` (schema e governance)

File di apprendimenti che deve essere sempre consultato e che nel tempo puo'
modificare gli altri file di contesto. Riceve **solo**: pattern ricorrenti,
opportunita' strategiche, warning. Spiega cosa va e cosa non va, per mantenere
efficienza. Niente copie di canonici, niente ripetizioni. Mantiene un backlog
della storicita' delle modifiche.

Schema:

```markdown
# Learnings - {Brand o Prodotto}

## Pattern ricorrenti
- [data] {pattern osservato} -> {implicazione operativa}

## Opportunita' strategiche
- [data] {opportunita'} -> {azione}

## Warning
- [data] {cosa evitare} -> {perche'}

## Changelog
- [data] {modifica applicata e a quale file di contesto}
```

Quando Matteo comunica il risultato di uno script, salva in
`sources/ads-performance/` la creatività e gli eventuali dati ricevuti,
se disponibili; altrimenti collega il brief o lo script già salvato.
Aggiungi una riga a `brand-context/ads-performance.md`. Riporta le sue parole anche se non ha
fornito KPI; non inventare numeri o attribuire il risultato al solo hook.
Collega l'ID dell'angolo se noto, insieme a hook, visual, format e struttura.
Nel prossimo ciclo proponi di mantenere il concetto e variare un elemento
tra apertura, parole, visual, format o persona. Aggiorna l'angle bank con il
risultato contestualizzato; porta in `learnings.md` i pattern che meritano
di guidare piu' ads. `[dichiarato: Matteo, 2026-11-26, feedback sugli script
performanti e sul loro riuso; inferito: stesso registro usato dalle statiche]`.

---

*Skill di Matteo Landi. LinkedIn: https://www.linkedin.com/in/matteolandidigital/*
