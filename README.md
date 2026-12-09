# Vie di arrampicata in Trentino

Pagina statica per filtrare e analizzare circa 855 vie. Non serve build né backend.

## File

- `index.html`: pagina completa (HTML, CSS, JS).
- `data/vie.tsv`: vie. La colonna `Zona` è l'id di una riga di `data/zone.tsv`.
- `data/zone.tsv`: zone (Monti, Gruppo, Sottogruppo, Parete, Settore). La pagina legge i due file con `fetch` e li unisce su `Zona`.
- `old/vie.tsv`: dati originali, solo lettura. Non li usa la pagina.
- `old/split_zone.py`: ha creato `data/` da `old/vie.tsv` (`python3 old/split_zone.py old/vie.tsv data`).

## Funzioni

- Frase-filtro sopra la lista: «Una via *sportiva* di grado *6a+ – 6c*, esposta *a sud*, da chiudere *in mezza giornata*, in *Valle del Sarca*.» Ogni parola sottolineata è un menu con valori pronti. La frase usa gli stessi filtri della barra laterale. Se un filtro della barra laterale non corrisponde a un valore pronto, la parola mostra il filtro com'è.
  - Tipo: la via ha almeno un grado in libera di quella scala (parametro `tipo` nell'URL).
  - Grado: fasce UIAA e francesi insieme, così la fascia resta se cambi tipo. Con «artificiale» le fasce sono A0, A0 – A1, ≥ A2.
- Filtri in una barra laterale fissa. Su mobile i filtri si aprono a schermo intero con il pulsante «Filtri».
- Ricerca testuale e interruttore «Solo vie con dati completi» (giudizio, esposizione e durata presenti).
- Tre istogrammi con doppio slider: UIAA, francese, artificiale. Un clic su una colonna seleziona solo quel grado.
- Ogni scala ha un interruttore: spento = la scala è esclusa.
- Una frase sopra i gradi spiega il filtro attivo.
- Menu dipendenti: Monti, Gruppo, Parete, Settore. Ogni menu mostra il numero di vie per voce.
- Quadrante dell'esposizione: un clic su una direzione la aggiunge o la toglie. Passano le vie con almeno una delle esposizioni scelte. Anche la rosa dei venti delle statistiche usa lo stesso filtro.
- Giudizio minimo, sotto l'esposizione: 5 stelle (esagoni). Un clic o un drag sulle stelle mostra le vie con almeno quel giudizio. Le mezze stelle ci sono solo dove i dati le hanno (0,5 e 4,5). Il «+» dopo le stelle vale Stupenda: le stelle diventano arcobaleno. Un clic sul valore già scelto toglie il filtro. Una via senza giudizio non passa. Parametro `giud` nell'URL.
- Slider per sviluppo, durata via, giornata (avvicinamento + via + discesa), avvicinamento e quota di partenza. Gli estremi sono il minimo e il massimo reali dei dati.
- Filtri attivi come chip: un clic sul chip rimuove il filtro.
- Tab **Vie**: lista ordinabile. Un clic su una via apre il dettaglio e il link alla relazione. I gradi in libera stanno su una riga, separati da virgola e colorati per scala. Il grado obbligato sta sotto.
  - La colonna dei tempi è una barra della giornata: avvicinamento, via e discesa, uno dopo l'altro. La scala è di almeno 12 h. Una via stimata ha la parte centrale tratteggiata.
  - La linea arancione indica le ore di luce di oggi a Trento: alba e tramonto calcolati a 46,07° N, senza l'ombra delle montagne. D'estate la scala sale a 15 h o 18 h, così la linea resta nella barra.
- Tab **Statistiche**: indicatori, rosa dei venti per l'esposizione, barre per comuni e giudizio. Un clic su un settore o su un giudizio attiva il filtro.
- Stato nell'URL: puoi copiare il link per condividere i filtri. Il tasto «indietro» annulla l'ultima modifica.
- Stile «guida cartacea» (righe sottili, doppia riga sotto il titolo) con i colori del mockup 1: bianco caldo, inchiostro, blu per le alpinistiche, arancio per le sportive, verde per le artificiali. Due font: Space Grotesk per titoli, nomi delle vie, gradi, frase-filtro e indicatori; Inter per testo, etichette e numeri piccoli, con cifre tabellari.
- Tema chiaro e scuro. Il tema segue il sistema, il pulsante ◐ lo cambia.

## Regole sui gradi

- I filtri e l'ordinamento usano solo `G. libera`. La pagina mostra `G. obbligato` a destra del grado, come «Obbl. 6a, A0», ma non lo filtra.
- Con uno slider attivo, la via passa se ha un grado della scala nell'intervallo e nessun grado più alto. In breve: il suo grado massimo sta nell'intervallo.
  - Esempio con UIAA solo VI: «V+, VI» passa, «VI, VI+» non passa.
  - Una via senza gradi UIAA non è toccata dallo slider UIAA, e una via senza gradi francesi non è toccata dallo slider francese. Esempio: con un filtro UIAA restano visibili le vie con soli gradi francesi, e viceversa.
  - La scala Artificiale parte da «libera» (via senza artificiale). Così «A0 – A4» mostra solo le vie con almeno un grado artificiale, «libera – A1» le vie con al massimo A1, anche senza artificiale. La colonna «libera» è tagliata in altezza: il numero esatto è nel tooltip. Esempio: UIAA solo VI e Artificiale solo A2 danno le vie con grado massimo VI e artificiale massimo A2.
  - Con più slider attivi, la via deve rispettare tutti gli slider.
- L'ordine dei gradi è nella costante `GRADES` in `index.html`. L'indice nella lista è la difficoltà.
- Scala esclusa (interruttore spento): non passa nessuna via con un grado di quella scala.
  - Esempio: per vedere solo vie sportive, spegni UIAA e Artificiale.
- Uno slider a fondo scala non filtra.
- Negli istogrammi una via conta una volta, nel suo grado massimo della scala. Così un clic su una colonna seleziona tante vie quante ne mostra la colonna. Ogni istogramma ignora il proprio filtro.
- Una scala esclusa conserva il suo intervallo, anche nell'URL. Se la riattivi, torna l'intervallo di prima.
- Slider numerici: se lo slider è attivo, una via senza quel dato non passa.

## Durata stimata

- Se manca `Min. via`, la pagina stima la durata: 0,6 min per metro di `Sviluppo` più 60 min, arrotondata a 30 min. Esempio: 300 m = 4h.
- La stima vale per la lista, lo slider Durata, l'ordinamento e le statistiche. Nella lista ha il segno «~».
- «Solo vie con dati completi» usa solo la durata vera, non la stima.
- Per l'ordinamento per grado la pagina converte UIAA in francese con la tabella `UIAA_FR` (da IV- a X+, per esempio VI+ = 6a+, VIII = 7a+, X = 8b+). Sotto IV- la conversione è approssimata.

## Uso in locale

`fetch` non funziona con `file://`. Avvia un server:

```sh
python3 -m http.server 8000
```

Apri `http://localhost:8000`.

## Pubblicazione

1. Fai commit di `index.html`, `data/` e `README.md`.
2. Su GitHub: *Settings → Pages → Branch: main, cartella `/ (root)`*.

## Aggiornare i dati

- Nuova via: aggiungi una riga in `data/vie.tsv`. Metti in `Zona` l'id di una zona di `data/zone.tsv`.
- Nuova zona: aggiungi una riga in `data/zone.tsv` con un id che non esiste.
- Mantieni la riga di intestazione e le colonne con gli stessi nomi.
