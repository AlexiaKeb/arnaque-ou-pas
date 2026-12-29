# Arnaque ou pas ?

Une petite app web gratuite, en français : on montre un SMS, un mail ou une capture d'écran, elle estime le risque d'arnaque et dit quoi faire.

- Tout se passe dans le navigateur : les messages et les images ne sont envoyés nulle part.
- Le pourcentage est une estimation selon des signes repérés, pas une certitude.

## Fichiers

- `index.html` : toute l'app
- `fra-ocr.js` : données de lecture du français pour [Tesseract](https://github.com/tesseract-ocr/tessdata_best) (Apache 2.0)
- `liste-amf.js` : sites des [listes noires de l'AMF](https://www.data.gouv.fr/organizations/autorite-des-marches-financiers/), data.gouv.fr, Licence Ouverte 2.0, fichier du 23 décembre 2026
