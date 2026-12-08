# Vie di arrampicata in Trentino

Pagina statica per filtrare e analizzare circa 855 vie. Non serve build né backend.

## File

- `index.html`: pagina completa (HTML, CSS, JS).
- `vie.tsv`: dati. La pagina lo legge con `fetch`.

## Funzioni

- Tre slider per il grado: UIAA, francese, artificiale. Ogni slider ha un minimo e un massimo.
- Istogramma per ogni scala. Ogni istogramma ignora il proprio slider.
- Menu dipendenti: Monti, Gruppo, Parete, Settore, Giudizio. Ogni menu mostra il numero di elementi.
- Statistiche: totali, esposizione, comuni, giudizio.
- Tabella ordinabile, con link alla relazione.

## Regole sui gradi

- La pagina legge `G. libera` e `G. obbligato`.
- Per ogni scala conta solo il grado massimo della via.
- Se uno slider non è a fondo scala, la via deve avere un grado di quella scala nell'intervallo.

## Uso in locale

`fetch` non funziona con `file://`. Avvia un server:

```sh
python3 -m http.server 8000
```

Apri `http://localhost:8000`.

## Pubblicazione

1. Fai commit di `index.html`, `vie.tsv` e `README.md`.
2. Su GitHub: *Settings → Pages → Branch: main, cartella `/ (root)`*.

## Aggiornare i dati

Sostituisci `vie.tsv`. Mantieni la riga di intestazione e le colonne con gli stessi nomi.
