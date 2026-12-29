# Arnaque ou pas ?

Une petite app web gratuite, en français : on montre un SMS, un mail ou une capture d'écran, elle estime le risque d'arnaque et dit quoi faire.

- Tout se passe dans le navigateur : les messages et les images ne sont envoyés nulle part.
- Le pourcentage est une estimation selon des signes repérés, pas une certitude.

## Fichiers

- `index.html` : toute l'app
- `fra-ocr.js` : données de lecture du français pour [Tesseract](https://github.com/tesseract-ocr/tessdata_best) (Apache 2.0)
- `liste-amf.js` : sites des [listes noires de l'AMF](https://www.data.gouv.fr/organizations/autorite-des-marches-financiers/), data.gouv.fr, Licence Ouverte 2.0, fichier du 23 décembre 2026
- `compte.js`, `config.js`, `admin/` : statistiques anonymes (Firebase « À qui le tour ? », collection `stats_arnaque`)
- `sw.js` : ouverture sans connexion
- `outils-version.sh` : à lancer avant chaque envoi, pour que l'app se mette à jour toute seule sur les téléphones (`version.txt`)

Pages : `presentation/`, `mentions-legales/`, `confidentialite/`, `cgu/`, `404.html`, styles dans `pages.css`.

La fenêtre Agent Estimation tient sur une ligne, entre `<!--PUB-->` et `<!--/PUB-->`. `window.aePubCan` la bloque sur un avis, un appel et « J'ai payé ». Pour la voir : ajouter `?pub` à l'adresse.

## Fiches par arnaque

Le texte est dans `outils-fiches.py`. Après une modification : `python3 outils-fiches.py`. Pas de fenêtre Agent Estimation sur ces pages : on peut y arriver juste après s'être fait avoir.

## Au changement de nom de domaine

1. Settings > Pages > domaine, puis la zone DNS.
2. Remplacer `https://alexiakeb.github.io/arnaque-ou-pas/` par la nouvelle adresse dans tous les fichiers, et l'ajouter à `SITE_HOTES` dans `config.js`.
3. Retirer `<meta name="robots" content="noindex">` (sauf `404.html` et `admin/`), relancer `python3 outils-fiches.py`, puis déclarer `sitemap.xml` dans la Search Console.
