# L'Arche aux crayons / The Crayon Ark

Livre de coloriage bilingue tiré de la Bible, 3-6 ans : 24 scènes, de la création au tombeau vide.

- `interieur.pdf` : 56 pages, 8,5 x 11 po, noir et blanc, sans fond perdu
- `couverture.pdf` : dos + tranche + face, fond perdu de 0,125 po compris
- `FICHE-AMAZON.md` : textes à copier dans KDP
- `config.json` : titre, sous-titre, auteur et année
- `scenes.py` : dessins et textes des scènes ; `base.py` : outils de dessin

Régénérer les PDF : `python3 livre.py && node rendu.js` (Playwright requis).
