# Federico Thiella

Sito accademico bilingue in HTML e CSS. Alla prima visita, la pagina iniziale usa l’italiano se è la lingua preferita del browser e apre la versione inglese (`en/index.html`) negli altri casi. I pulsanti IT ed EN salvano la scelta per le visite successive nello stesso browser.

## Pubblicazione su GitHub Pages

1. Estrai l’archivio. Per ottenere l’indirizzo personale `nomeutente.github.io`, usa un repository con lo stesso nome. Per un sito di progetto puoi usare un altro nome.
2. Carica il **contenuto** dell’archivio nel ramo `main`. Il file `index.html` deve trovarsi alla radice del repository insieme alle cartelle `assets`, `en` e al file `.nojekyll`.
3. Apri **Settings → Pages** e seleziona **Deploy from a branch**, ramo **main**, cartella **/(root)**. Salva la configurazione. GitHub mostrerà l’indirizzo del sito quando la distribuzione sarà completata.

I percorsi di pagine, caratteri, immagini e PDF sono relativi. Puoi aprire la pagina iniziale anche sul tuo computer. [Documentazione di GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

## Aggiornamento dei contenuti

Per aggiungere un lavoro, un titolo di studio, un seminario o una visita, modifica l’elenco corrispondente in `scripts/content.py`. Ogni voce contiene i testi per entrambe le lingue. Esegui quindi `python3 scripts/build.py` e salva anche le due pagine HTML aggiornate nel repository. Il comando usa soltanto la libreria standard di Python.

I testi di presentazione si trovano in `scripts/build.py`. Il foglio di stile è `assets/style.css`. Per una modifica manuale alle pagine puoi anche intervenire direttamente su `index.html` ed `en/index.html`. Una successiva generazione sostituirà quelle modifiche.

I CV sintetici sono già inclusi in `assets` e puoi sostituirli con i tuoi PDF mantenendo gli stessi nomi. Per rigenerare i CV sintetici di questa prima versione, esegui `python3 -m pip install reportlab` in un ambiente virtuale e poi `python3 scripts/cv.py`. Il modello PDF è di una pagina e può essere esteso quando il curriculum sarà più lungo.

I font Latin Modern sono distribuiti con la licenza inclusa in `assets/latin-modern-license.txt`.
