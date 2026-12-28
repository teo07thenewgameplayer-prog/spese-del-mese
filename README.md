# Spese del mese

App per registrare le spese e capire dove vanno i soldi.

## [Apri l'app](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/)

È gratuita, non serve registrarsi e non c'è nulla da scaricare da questa pagina: si apre dal link qui sopra e si aggiunge alla schermata Home. Funziona anche senza internet.

- Spese con categoria, carta o contanti, nota e data
- Prelievi, per vedere in cosa finiscono i contanti
- Busta paga e altre entrate, per vedere quanto resta e quanto puoi spendere al giorno
- Saldo di conto e contanti, con salvadanai per emergenze e obiettivi
- Piano del mese, facoltativo, per dividere lo stipendio tra le categorie
- Budget del mese e limiti per categoria
- Vista per mese e per anno, con confronti e filtri
- Categorie personali, spese rapide, cestino e backup

## Installarla

**iPhone:** apri il link in Safari, tocca Condividi, poi "Aggiungi alla schermata Home".

**Android:** apri il link in Chrome, apri il menu, poi "Aggiungi a schermata Home" o "Installa app".

## Come si usa

[Guarda il video di un minuto](https://teo07thenewgameplayer-prog.github.io/spese-del-mese/video/guida.mp4). Il manuale completo è nell'app: **Profilo → Come si usa**.

## Languages

Italiano, English, Français, Deutsch, Español. Language and currency are chosen the first time you open the app and can be changed in the Profile. Expenses stay on your device: no account, nothing is sent online.

## Dove stanno i dati

Solo sul dispositivo. Nessuna spesa viene inviata online o salvata in questo repository. Fai un backup dalla scheda **Profilo** ogni tanto, e sempre prima di cambiare telefono.

## File

| File | A cosa serve |
|---|---|
| `index.html` | Tutta l'app |
| `versione.json` | Il numero dell'ultima versione, per avvisare degli aggiornamenti |
| `sw.js` | La fa funzionare senza internet |
| `manifest.webmanifest` | Nome, icona e colori quando è installata |
| `video/` | I video della guida, girati sull'app vera |
| `strumenti/gira-video.py` | Rigira i video quando l'app cambia |
| `strumenti/musica.py` | Compone la musica dei video (originale) |
| `fonts/`, `icone/` | Caratteri (licenza OFL) e icone |

## Pubblicare un aggiornamento

1. In `index.html` aggiungi una riga in cima a `NEWS`, con numero, data e novità.
2. Scrivi lo stesso numero in `versione.json` e in `CACHE` dentro `sw.js`.

3. Se cambia qualcosa che si vede, aggiorna il manuale (`guideD` in `index.html`) e, per le novità grandi, aggiungi un video breve in `video/`.

Le spese non si perdono: stanno nel `localStorage` del dispositivo, non in questi file.
