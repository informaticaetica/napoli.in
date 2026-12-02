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
