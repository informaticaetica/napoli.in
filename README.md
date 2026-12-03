# Napoli Incoming

Guida bilingue agli alloggi a Napoli e dintorni. Le pagine statiche sono in `docs/`, compatibili anche con GitHub Pages da `main` e cartella `/docs`.

## Anteprima e aggiornamenti

Servono Python 3.9 o superiore per rigenerare le pagine e nessuna dipendenza aggiuntiva.

```sh
python3 scripts/build.py
python3 -m http.server 3000 --directory docs
```

Modifica `scripts/content.py` per aggiornare zone, host e offerte. I testi bilingui sono nell’ordine italiano, inglese. Aggiungi un host con uno slug univoco e assegna una zona esistente. Conserva lo stesso slug per entrambe le versioni. Per le foto usa esclusivamente fotografie reali con pubblico dominio documentato. Salva il file in `docs/assets/` e compila descrizioni alternative e URL della fonte. Le foto di archivio della guida riportano la fonte su Wikimedia Commons.

Casa Decumani e la sua offerta servono a mostrare il modello. Le schede dimostrative sono escluse dagli elenchi delle strutture prenotabili e delle offerte attive. Il generatore esclude le offerte scadute dagli elenchi e mantiene accessibile la pagina con lo stato aggiornato. Rigenera e ripubblica alla scadenza delle offerte reali, oltre che quando modifichi i contenuti.

## Visite per pagina

Il sito può usare GoatCounter come servizio esterno. Crea un sito nel pannello GoatCounter e inserisci il relativo codice nella costante `siteCode` di `docs/assets/analytics.js`. Lo script si carica sui domini `napoli.in` e `www.napoli.in` dopo la configurazione. Il pannello mostra le visualizzazioni per percorso. Le due lingue hanno URL distinti e compaiono separatamente nel report. Aggiorna l’informativa del sito con il servizio effettivamente attivato prima della pubblicazione.

## Elenco dei B&B di Napoli

Le schede editoriali si basano sui dati pubblici di Bed-and-Breakfast.it, raccolti nella data indicata in `scripts/bnb.json`. La selezione comprende strutture nel comune di Napoli dichiarate come BedAndBreakfast dalla fonte. Fra quelle con almeno 8,5/10 e 5 recensioni, sono state selezionate le 100 con più giudizi, a parità di volume usando il punteggio. Il campione effettivo va da 8 a 299 recensioni. In ogni zona l’ordine usa la valutazione ponderata con 20 osservazioni di riferimento a 9/10. Le schede rinviano alle recensioni originali e non ripubblicano foto, prezzi o testi dalla fonte.

Ogni scheda riporta separatamente il sito della struttura e la fonte delle recensioni. Le pagine Beb.it sono indicate come pagine della struttura ospitate sul portale. Per i siti non confermati, la scheda conserva il riferimento alla fonte delle recensioni.
