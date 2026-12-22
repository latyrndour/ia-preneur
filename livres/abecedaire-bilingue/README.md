# L'ABC des mots jumeaux / Twin Words ABC

Abécédaire bilingue à colorier, 3-5 ans. Chaque mot commence par la même lettre en français et en anglais.

- `interieur.pdf` : 60 pages, 8,5 x 11 po, noir et blanc, sans fond perdu
- `couverture.pdf` : dos + tranche + face, fond perdu de 0,125 po compris
- `FICHE-AMAZON.md` : textes à copier dans KDP, prix, étapes de lancement
- `ebook.epub`, `couverture-ebook.jpg`, `FICHE-EBOOK.md` : version ebook en couleur pour tablettes (`python3 ebook.py pages && node ebook.js && python3 ebook.py epub`)
- `ebook-pour-kindle-create.pdf` : pages de l'ebook à importer dans Kindle Create pour exporter un KPF
- `ebook.docx`, `interieur.docx` : versions Word (`python3 word.py images && node word.js && python3 word.py docx`)
- `config.json` : nom d'auteur et année

Régénérer les PDF après une modification : `python3 livre.py && node rendu.js` (Playwright requis).
Si le nombre de pages change, la tranche de la couverture se recalcule seule.
