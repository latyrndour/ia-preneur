# L'ABC des mots jumeaux / Twin Words ABC

Abécédaire bilingue à colorier, 3-5 ans. Chaque mot commence par la même lettre en français et en anglais.

- `interieur.pdf` : 60 pages, 8,5 x 11 po, noir et blanc, sans fond perdu
- `couverture.pdf` : dos + tranche + face, fond perdu de 0,125 po compris
- `FICHE-AMAZON.md` : textes à copier dans KDP, prix, étapes de lancement
- `interieur.docx` : version Word de l'intérieur (`python3 word.py`)
- `config.json` : nom d'auteur et année

Régénérer les PDF après une modification : `python3 livre.py && node rendu.js` (Playwright requis).
Si le nombre de pages change, la tranche de la couverture se recalcule seule.
