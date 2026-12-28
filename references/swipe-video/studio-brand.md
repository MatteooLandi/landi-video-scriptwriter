# Studiare le ads dei brand che Matteo ammira

Stato **BOZZA** dal 2026-12-28.

Matteo sceglie i brand e noi studiamo i loro annunci migliori, per imparare come sono scritti e costruiti (`dichiarato: Matteo, 2026-12-28`).

I passi sono `proposta di Claude` e non sono ancora stati provati.

## I principi

1. **Si cerca la forma.** Il concetto di un hook spesso è già giusto, quello che manca è la struttura della frase (`dichiarato: Matteo, 2026-12-28`).
2. **Una struttura vale se torna.** Un'ossatura vista in un annuncio solo è uno spunto. Diventa un modello quando compare in almeno due brand.
3. **La Libreria inserzioni non mostra le vendite.** Un annuncio acceso da mesi e molto visto dà un segnale pubblico, i risultati li conosce solo il brand.
4. **Si prende l'ossatura, le parole si scrivono da zero.** Il testo è di chi ha fatto l'annuncio, quindi l'hook si cita con al massimo 15 parole e il link.
5. **Si legge sempre il media, mai solo il testo dell'annuncio.** Il testo primario e il titolo spesso sono riusati identici su annunci diversi (per esempio Flakes), quindi l'hook sta nel video o nell'immagine (`dichiarato: Matteo, 2026-12-28`, "ogni volta che dobbiamo fare analisi di ads competitor dobbiamo fare questo").

## Che cosa serve da Matteo

- Il nome del brand e il link alla pagina o al sito.
- Una riga su che cosa ammira, per esempio gli hook, il montaggio o le immagini.

## Come si fa

1. **Trova la pagina giusta.** Si verifica l'ID della pagina nella Libreria inserzioni, perché il nome può portare a un altro marchio.

   Per esempio due pagine si chiamano quasi uguale, si tiene quella che porta al sito del brand.
2. **Raccogli.** Fino a 30 annunci per brand, video e immagini, partendo da quelli con più impression e accesi da almeno 30 giorni. Comandi in `ad-analysis.md`, sezione 2, della skill `research-competitors`. Dal Brain, al posto della cartella cliente si passa `brand-template`, che dà solo gli accessi d'agenzia. Gli export vanno in `sources/video-ads-swipe/<brand>/raw/annunci-competitor/<brand>.json`.

   Per esempio un brand ha 80 annunci attivi, si leggono i 30 più visti fra quelli accesi da un mese.
3. **Leggi per intero.** Parlato, scritte e scene di ogni annuncio, con `competitor_ads.py prepara` e poi `leggi`.

   Per esempio di un video da 40 secondi restano la trascrizione, le scritte e una riga per scena.
4. **Smonta l'hook.** Per ogni annuncio si compila la scheda qui sotto.
5. **Conta.** Le ossature uguali si mettono insieme, con quanti annunci e quanti brand le usano.

   Per esempio "[ogni volta che] + [cosa andava storto]" compare in 7 annunci di 3 brand.
6. **Porta in chat le strutture.** Ogni struttura arriva con un esempio, il link e una versione scritta per un nostro prodotto. Entra nella skill dopo il sì di Matteo.

## La scheda di un annuncio

| Campo | Esempio illustrativo |
|---|---|
| Brand, link, formato | video, borraccia termica |
| Acceso da, posto per impression, copie | 120 giorni, terzo, 4 copie |
| Ossatura dell'hook | [ogni volta che] + [situazione] + [cosa andava storto] |
| Primi 3 secondi | mano che versa acqua tiepida, scritta "di nuovo" |
| Come entra il body | la prima frase risponde con "Invece" |
| Quando compare il prodotto | secondo 5 |
| Livello di consapevolezza | problem aware |
| Ordine dei blocchi | problema, prodotto, prova, obiezione, invito |
| Che cosa tiene lì | si vuole sapere come ha risolto |

Per le immagini si scrivono anche dove sta il titolo, che cosa si legge per primo e quante parole ci sono.

## Dove finisce

- Le strutture approvate vanno in una scheda per struttura in questa cartella, con livello di prova "segnale pubblico".
- La sezione 6.0a di `../01-hook-system.md` le usa prima delle librerie.
- Video e immagini restano solo sul computer, nel Brain entrano le letture.
