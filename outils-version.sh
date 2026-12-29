#!/bin/sh
# À lancer avant chaque envoi : les téléphones comparent cette version à la leur et se mettent à jour tout seuls
cd "$(dirname "$0")" || exit 1
v=$( (sed -E 's# data-v="[a-z0-9]*"##' index.html; cat config.js compte.js liste-amf.js fra-ocr.js; sed "s#aop-[a-z0-9]*'#aop-'#" sw.js) | sha1sum | cut -c1-10)
sed -i -E "s#<html lang=\"fr\"( data-v=\"[a-z0-9]*\")?>#<html lang=\"fr\" data-v=\"$v\">#" index.html
sed -i "s#const V='aop-[a-z0-9]*'#const V='aop-$v'#" sw.js
printf '%s' "$v" > version.txt
echo "$v"
