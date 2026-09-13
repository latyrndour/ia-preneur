# IA preneur — marketplace experts IA

Landing page de validation pour **IA preneur**, une marketplace qui connecte les consultants de Chatflow et les diplômés de l'Apreneur Académie avec des entreprises cherchant de l'aide en implantation IA, formation, ou accompagnement sectoriel.

**En ligne :** https://subtle-biscuit-7c5123.netlify.app/

## Fichiers

- `prompt-claude-design_v1.md` — le prompt utilisé pour générer le design initial dans Claude Design
- `index_final.html` — version de référence, validée, de la page (`Mandat IA - Landing v2.dc.html` du projet Claude Design), en HTML/CSS/JS autonome
- `index.html` — copie exacte de `index_final.html`, nommée ainsi car Netlify (et l'hébergement statique en général) exige ce nom de fichier à la racine du dépôt

## État

- Design validé dans Claude Design (projet `Site marketplace IA preneur`)
- Page implémentée en statique, responsive, sans dépendance externe (hors Google Fonts)
- Ce dossier est son propre dépôt Git, séparé du workspace Jarvis (voir `.gitignore` à la racine du workspace), poussé sur GitHub (`latyrndour/ia-preneur`) et déployé sur Netlify — **en ligne et validé**
- **Formulaires non branchés** : les deux formulaires (« Je cherche un expert » / « Je veux des mandats ») affichent une confirmation visuelle mais n'envoient encore les données nulle part. Un backend reste à choisir (Notion, Google Sheets, Formspree...) avant mise en ligne — voir le commentaire `TODO` dans `index_v1.html`.

## Prochaines étapes possibles

- Brancher les formulaires à un backend de capture de leads
- Remplacer le placeholder visuel du hero par une vraie image ou capture d'écran
- Choisir un hébergement (ex. Vercel — clé déjà prévue dans `.env`) et un nom de domaine
