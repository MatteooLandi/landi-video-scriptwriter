# 14 - Review dell'esperto di vendita

Stato **BOZZA** dal 2026-12-22.

Matteo ha chiesto di aggiungerla e di provarla sul prossimo script completo
`[dichiarato: Matteo, 2026-12-22]`.

Esce dalla bozza con il suo sì dopo quella prova.

Dove non c'è una marca diversa, il dettaglio del passaggio è `[proposta di Claude]`.

---

## A cosa serve

Ogni reviewer risponde a una domanda diversa:

- Voice, come suona questa riga?
- Grounding, questa riga è vera?
- Esperto di vendita, lo script convince a comprare?

Quattro principi reggono tutto il resto.

1. **L'esperto propone e Matteo decide.** Angolo e parlato sono scelte sue, quindi
   l'agente non modifica nessun file.
2. **La review arriva prima del sì sullo script.** Dopo il sì il parlato è fermo, e
   ogni riga cambiata dopo i gate va ricontrollata `[dichiarato: Matteo, 2026-12-22]`.
3. **I fatti vincono sulla vendita.** Se una riga più forte va contro il registro dei
   claim, si propone la versione che regge.
4. **Un parere si chiama parere.** L'agente attribuisce a Georgi solo le regole qui
   sotto e firma tutto il resto come parere suo.

---

## Quando gira

| Richiesta | Gira? |
|---|---|
| Script nuovo completo (hook, body e CTA) | Sì, prima della fermata 2 |
| Riscrittura che cambia il body | Sì, prima della fermata 2 |
| Solo hook, varianti di una riga, piccole correzioni | No |
| Traduzione o adattamento di uno script già approvato | No |
| Compilazione di uno script già approvato in chat | No |
| Matteo la chiede | Sì, sempre |

Matteo ha confermato i "No" su hook singoli, varianti di una riga, traduzioni e piccole
correzioni `[dichiarato: Matteo, 2026-12-22]`.

Il motivo dei "No" è il costo.

Nella prima prova la review è durata circa 2 minuti e ha usato circa 126.000 token
(una sola misura, 2026-12-22).

---

## Cosa riceve l'agente

Lancia `sales-reviewer-landi` con questi dati nel messaggio, così non deve cercarli.

- Lo script completo in parlato, con il nome di ogni blocco.
- Il pubblico, l'angolo e il format scelti da Matteo.
- Il numero di parole del percorso più lungo (hook più body più CTA).
- I claim usati, ognuno con quello che dice il registro del cliente e la decisione in vigore.
- I blocchi da cui partono gli hook corti, perché una riga nuova deve reggere anche lì.

Quando `sales-reviewer-landi` manca tra gli agenti della sessione, il suo posto lo
prende un agente generico che riceve il testo di questo file.

Senza la possibilità di lanciare agenti, la chat dice che la review non è stata fatta.

---

## Le regole di Stefan Georgi

Sono parafrasi di pagine pubbliche, lette il 2026-12-22.

Il suo corso non è tra le fonti.

Delle due interviste sono state usate solo le parti lette per esteso.

| ID | Regola | Fonte |
|---|---|---|
| `georgi-01` | Il meccanismo unico ha due metà collegate. La prima spiega perché finora il cliente non ha risolto. La seconda spiega perché con questo prodotto ci riesce. | [A], [B] |
| `georgi-02` | Il meccanismo sta in poche frasi, una conseguenza dopo l'altra. | [C] |
| `georgi-03` | L'ordine è apertura, storia, causa del problema, soluzione, prodotto, chiusura, FAQ. Vale anche per i testi brevi, cambia il tempo dato a ogni parte. | [A] |
| `georgi-04` | Le esperienze negative con le alternative servono a far riconsiderare la scelta, senza diffamare i concorrenti. | [A] |
| `georgi-05` | Dire quanto è veloce o facile aiuta, finché è onesto. | [E] |
| `georgi-06` | La storia di una persona convince più di una statistica. | [D] |
| `georgi-07` | Nella storia si deve riconoscere la maggior parte del pubblico. È breve e porta verso l'acquisto. | [E] |
| `georgi-08` | L'apertura aggancia in pochi secondi, perché chi guarda si sente capito. | [E] |
| `georgi-09` | Nelle pagine di vendita le FAQ stanno dopo la chiusura. | [A] |
| `georgi-10` | Il tono è da conversazione, mai da pubblicità. | [E] |
| `georgi-11` | La chiusura mostra i benefici, la vita col prodotto e il confronto con le altre opzioni, poi dice chiaramente di comprare. | [A] |

Fonti:

- [A] [The RMBC Method for better copy](https://www.stefanpaulgeorgi.com/the-rmbc-method-for-better-copy/)
- [B] [Here's how unique mechanisms work](https://www.stefanpaulgeorgi.com/?p=3666)
- [C] [Quick tip, unique mechanism](https://stefanpaulgeorgi.com/blog/quick-tip-unique-mechanism)
- [D] [Intervista a The Copywriter Club, episodio 171](https://thecopywriterclub.com/sales-letters-stefan-georgi)
- [E] [Intervista a Smart Passive Income, episodio 623](https://www.smartpassiveincome.com/session623)

### Cosa manca in queste pagine

Georgi non spiega come si prova un claim, come si parla di sicurezza del prodotto,
dove girare o come leggere il testo ad alta voce.

Su questi temi valgono il registro dei claim e gli altri reference della skill.

---

## Come si applicano a un video breve

- **L'obiezione resta prima della CTA.** `georgi-09` riguarda le pagine di vendita. In un
  video l'obiezione si risolve prima dell'invito a comprare `[dichiarato: Matteo, 2026-12-22]`.
- **Un dato educativo non deve rendere superfluo il prodotto.** Se il video dice che una
  cosa non è necessaria, poi mostra perché a questa persona serve lo stesso.
  - Prima "Il caffè si può bere anche freddo. Io però lo preferisco caldo."
  - Dopo "Ho letto che il caffè si può bere anche freddo. Ci ho provato in ufficio e l'ho lasciato lì."
- **La durata promessa deve essere vera.** Le parole divise per 160 danno i minuti di
  parlato, quindi "resta un minuto" su uno script di 290 parole è una promessa falsa.
- **Una riga nuova non rompe quelle vicine.** Dopo ogni proposta controlla che persone e
  oggetti siano già stati nominati (principio 33 di `02-writing-principles.md`), anche nei
  percorsi con hook corto.

---

## Cosa consegna l'agente

1. Il meccanismo dello script in due righe, causa del problema e soluzione, e se è chiaro.
2. Al massimo 3 debolezze, dalla più pesante, ognuna con questi dati:
   - riga attuale
   - riga proposta
   - regola usata (`georgi-04`) oppure "parere mio"
   - cosa si perde con la modifica
3. I punti in cui vendita e prudenza sui claim si scontrano, con la versione che regge.
4. Cosa non ha potuto giudicare.

---

## Cosa fa la skill con il report

1. Controlla ogni riga proposta con il registro dei claim, la lettura ad alta voce e
   `voice-lint.py`.
2. Mostra il report in chat sotto la bozza dello script, con riga attuale e riga proposta.
3. Se non è d'accordo con un rilievo, lo riporta lo stesso e dice perché in una riga.
   Nessun rilievo sparisce in silenzio.
4. Aspetta la scelta di Matteo. Le righe che accetta entrano nella bozza, poi lo script
   prosegue con la fermata 2 di `12-umano-nel-loop.md`.
5. Nella nota interna del brief scrive la data della review e quali proposte sono state accettate.

---

## Come si decide se tenerla

Sul prossimo script completo si segnano tre cose:

- quante debolezze Matteo ha riconosciuto come vere
- quante righe proposte ha accettato, anche con modifiche
- quanto è costata in tempo e token

Dopo la prova Matteo dice se resta, se cambia o se si toglie.

---

*Skill di Matteo Landi*
