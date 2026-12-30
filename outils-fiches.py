#!/usr/bin/env python3
"""Fabrique les pages arnaques/<nom>/ et arnaques/, et met à jour sitemap.xml et llms.txt.
Modifier le texte ici, puis lancer : python3 outils-fiches.py"""
import json,re,html,pathlib
R=pathlib.Path(__file__).resolve().parent
U=re.search(r'rel="canonical" href="([^"]+)presentation/"',(R/'presentation/index.html').read_text()).group(1)
ROBOTS='<meta name="robots" content="noindex">' if 'content="noindex"' in (R/'presentation/index.html').read_text() else ''
JOUR='2026-12-29'
CARTE="Bloquez votre carte|Dans l'app de votre banque, ou au 0 892 705 705 (24h/24, payant)."
BANQUE="Appelez votre banque|Tout de suite, au numéro écrit sur votre carte."
VIREMENT="Appelez votre banque|Demandez le rappel du virement. Chaque minute compte, sans garantie de retour."
PREUVES="Gardez les preuves|Messages, captures d'écran, numéros, relevés."
PLAINTE="Portez plainte|Au commissariat ou à la gendarmerie. Info Escroqueries vous conseille gratuitement : 0 805 805 817."
MEFIANCE="Restez méfiant|Une fausse « banque » peut vous rappeler dans les jours qui viennent."
S33="Transférez le SMS au 33700|C'est gratuit. Puis effacez-le."
# nom, titre court, titre Google, description, h1, qui écrit, message, signes, réflexes, déjà fait (titre, étapes), questions, voisines
F=[
('faux-colis','Le faux colis',"Faux SMS de colis : le reconnaître et réagir","SMS de colis bloqué, frais à payer : les signes d'une arnaque, quoi faire, et les gestes si vous avez déjà donné votre carte.","SMS « colis bloqué » : arnaque ?",'SMS',"Votre colis n'a pas pu être livré. Réglez 1,99 € de frais : suivi-livraison.example",
 ["Il faut payer une petite somme","Le lien a une adresse bizarre","Vous n'attendez rien, ou il ne dit pas quel colis"],
 ["Ne touchez pas le lien|Même pour regarder.","Vérifiez vous-même|Ouvrez le site du vendeur et suivez votre colis depuis là.",S33],
 ("Vous avez donné votre carte ?",[CARTE,"Contestez les paiements|Signalez à la banque chaque paiement inconnu.",MEFIANCE]),
 [("J'ai cliqué, mais je n'ai rien rempli. C'est grave ?","En général, non. Fermez la page et n'installez rien. Si une application s'est installée, supprimez-la et surveillez vos comptes."),("Pourquoi demander seulement 1,99 € ?","Pour ne pas vous inquiéter. Le but est d'avoir votre numéro de carte, pas ces 2 euros."),("J'attends vraiment un colis. Que faire ?","Passez par le site où vous avez commandé, jamais par le lien du SMS.")],
 ['faux-conseiller-bancaire','fausse-amende','fausse-carte-vitale-cpf']),
('faux-conseiller-bancaire','Le faux conseiller bancaire',"Faux conseiller bancaire : raccrocher et réagir","Un appel du « service fraude » de votre banque ? Les signes du faux conseiller, quoi faire, et les gestes si vous avez validé ou donné un code.","Votre banque appelle : vraie ou fausse ?",'Appel',"Bonjour, service fraude. Un achat de 890 € est en cours. J'ai votre RIB, je vais vous aider à l'annuler.",
 ["Il faut agir tout de suite","Il veut un code, ou que vous validiez dans l'app","Il ne vous laisse pas raccrocher"],
 ["Raccrochez|Même s'il insiste. Même si c'est impoli.","Rappelez vous-même|Au numéro écrit sur votre carte.","Ne donnez rien|Ni code, ni mot de passe, ni carte à un coursier."],
 ("Vous avez donné un code ou validé ?",[BANQUE,"Faites tout bloquer|Carte, virements et accès à vos comptes.","Changez vos mots de passe|Et vérifiez qu'aucun bénéficiaire n'a été ajouté.",PREUVES,PLAINTE]),
 [("Il connaît mon RIB et mon adresse. C'est bien ma banque ?","Non, cela ne prouve rien. Beaucoup de nos données ont fuité, et les escrocs s'en servent."),("Le numéro de ma banque s'affiche. C'est une preuve ?","Non. Un escroc peut faire afficher un faux numéro."),("La banque va-t-elle me rembourser ?","Ça dépend. Demandez-le vite, par écrit. En cas de refus, vous pouvez saisir gratuitement le médiateur de la banque.")],
 ['faux-colis','faux-support-informatique','voix-clonee-ia']),
('maman-nouveau-numero','« Maman, nouveau numéro »',"« Maman, j'ai changé de numéro » : arnaque ?","Un message d'un enfant qui a cassé son téléphone et demande de l'argent ? Comment vérifier, et quoi faire si vous avez déjà payé.","« Maman, j'ai changé de numéro »",'SMS',"Coucou maman, mon téléphone est cassé, voici mon nouveau numéro. Écris-moi vite sur WhatsApp.",
 ["Le numéro est inconnu","Il ne dit pas son prénom","Il ne peut jamais vous parler"],
 ["Appelez son ancien numéro|Très souvent, votre enfant répond.","Posez une question|Une chose que lui seul connaît.","Ne payez rien|Tant que vous n'avez pas entendu et vérifié."],
 ("Vous avez fait un virement ?",[VIREMENT,"Coupez le contact|Et ne payez rien de plus.",PREUVES,PLAINTE]),
 [("Comment ont-ils su que j'ai un enfant ?","Ils ne le savent pas. Le même message part à des milliers de gens."),("J'ai répondu, mais je n'ai pas payé. Que faire ?","Bloquez le numéro et transférez le premier SMS au 33700. Méfiez-vous des prochains messages."),("Comment protéger ma famille ?","Choisissez ensemble un mot secret, à demander avant tout envoi d'argent.")],
 ['voix-clonee-ia','vote-whatsapp-pirate','arnaque-sentimentale']),
('vote-whatsapp-pirate','Le vote qui pirate WhatsApp',"Vote WhatsApp et QR code : l'arnaque expliquée","Une amie vous demande un vote pour une petite danseuse, avec un QR code ? Votre WhatsApp peut être piraté. Comment chasser l'intrus.","Un vote sur WhatsApp ? Attention.",'WhatsApp',"Coucou ! Tu peux voter pour la fille d'une amie ? Elle danse. Scanne le QR code avec ton WhatsApp.",
 ["Un vote passe par votre WhatsApp","On vous demande un code ou un QR code","L'amie qui écrit est peut-être déjà piratée"],
 ["Ne scannez pas|Un vrai vote n'a pas besoin de WhatsApp.","Appelez votre amie|Par un appel normal, pas par WhatsApp.","Prévenez-la|Son compte est peut-être piraté, sans qu'elle le sache."],
 ("Vous avez scanné ou donné un code ?",["Chassez l'intrus|Dans WhatsApp, ouvrez « Appareils connectés » et déconnectez ce que vous ne connaissez pas.","Compte perdu ?|Reconnectez-vous avec votre numéro et le code reçu par SMS. Ne donnez ce code à personne.","Verrouillez|Activez la « Vérification en deux étapes » dans les réglages du compte.","Prévenez vos proches|Par SMS ou par téléphone. L'escroc leur écrit peut-être déjà."]),
 [("Mon WhatsApp marche encore. Suis-je tranquille ?","Pas forcément. L'escroc peut lire et écrire en même temps que vous. Regardez « Appareils connectés »."),("Que cherchent-ils ?","À demander de l'argent à vos contacts, en se faisant passer pour vous."),("Un proche a payé à cause de mon compte. Que faire ?","Il doit appeler sa banque tout de suite, puis porter plainte. Gardez tous les messages.")],
 ['maman-nouveau-numero','voix-clonee-ia','faux-acheteur-vinted-leboncoin']),
('voix-clonee-ia','La voix copiée par une IA',"Voix clonée par IA : l'arnaque au faux proche","C'est sa voix, il pleure, il lui faut de l'argent. Comment vérifier que c'est vraiment votre proche, et quoi faire si vous avez payé.","C'est sa voix. Mais est-ce lui ?",'Vocal',"Papa, j'ai eu un accident, je suis au commissariat. Il me faut 1 200 € tout de suite, ne dis rien à maman.",
 ["Une urgence, souvent avec des larmes","De l'argent, tout de suite","« N'en parle à personne »"],
 ["Raccrochez|Une voix ne prouve plus rien.","Rappelez votre proche|Sur son numéro habituel. Pas de réponse ? Appelez quelqu'un près de lui.","Demandez le mot secret|Choisissez-en un en famille, dès ce soir."],
 ("Vous avez envoyé de l'argent ?",[VIREMENT,PREUVES,PLAINTE,"Prévenez votre famille|L'escroc peut essayer avec un autre proche."]),
 [("Peut-on vraiment copier une voix ?","Oui. Un court extrait suffit, par exemple un message vocal ou une vidéo publiée en ligne."),("En vidéo aussi ?","Oui, le visage peut être truqué. Rappelez toujours vous-même."),("Comment choisir un mot secret ?","Un mot simple, jamais écrit sur internet, que toute la famille retient.")],
 ['maman-nouveau-numero','vote-whatsapp-pirate','faux-conseiller-bancaire']),
('fausse-amende','La fausse amende',"Fausse amende par SMS : la reconnaître et réagir","Un SMS vous réclame une amende impayée ? L'ANTAI n'envoie jamais de SMS. Comment vérifier, et quoi faire si vous avez payé.","Une amende par SMS ? Arnaque.",'SMS',"Amende impayée de 35 €. Réglez sous 24h pour éviter 135 € : amende-info.example",
 ["L'ANTAI, qui gère les amendes, n'envoie jamais de SMS","On vous presse avec une majoration","L'adresse n'est pas amendes.gouv.fr"],
 ["Ne touchez pas le lien|Même s'il a l'air officiel.","Vérifiez vous-même|Tapez amendes.gouv.fr : c'est le seul site officiel pour payer.",S33],
 ("Vous avez donné votre carte ?",[CARTE,"Contestez les paiements|Signalez à la banque chaque paiement inconnu.",MEFIANCE]),
 [("J'ai vraiment eu un PV. Comment savoir ?","Regardez sur antai.gouv.fr, avec les numéros écrits sur l'avis reçu."),("Et si l'amende arrive par mail ?","Méfiance aussi : de faux mails circulent. Ne passez pas par le lien, tapez l'adresse vous-même."),("Et un papier sur le pare-brise ?","De faux avis avec un QR code existent. Ne scannez pas : tapez l'adresse officielle.")],
 ['faux-colis','fausse-carte-vitale-cpf','faux-conseiller-bancaire']),
('fausse-carte-vitale-cpf','La carte Vitale, le CPF',"Faux SMS carte Vitale ou CPF : quoi faire ?","Carte Vitale qui expire, droits CPF perdus, remboursement surprise : reconnaître les faux messages d'administration et réagir.","Carte Vitale, CPF : vrai message ?",'SMS',"Votre carte Vitale expire. Mettez votre dossier à jour : vitale-dossier.example",
 ["On menace vos droits","Un remboursement tombe du ciel","On vous demande votre carte bancaire"],
 ["Ne touchez pas le lien|Même avec le bon logo.","Allez-y vous-même|Tapez ameli.fr ou moncompteformation.gouv.fr dans votre navigateur.",S33],
 ("Vous avez rempli le formulaire ?",[CARTE,"Changez vos mots de passe|En commençant par votre boîte mail.",MEFIANCE,PREUVES]),
 [("Ma carte Vitale peut-elle expirer ?","Non, elle n'a pas de date d'expiration. On la met simplement à jour, par exemple en pharmacie."),("Mes droits CPF vont-ils disparaître ?","Ils n'expirent pas pendant votre vie active. Personne ne doit vous presser."),("J'ai donné mon numéro de sécurité sociale. Que faire ?","Prévenez votre caisse depuis votre compte ameli, et méfiez-vous des appels qui suivent.")],
 ['fausse-amende','faux-colis','faux-conseiller-bancaire']),
('faux-acheteur-vinted-leboncoin','Le faux acheteur',"Faux acheteur Vinted ou Leboncoin : l'arnaque","« J'ai payé, entrez votre carte pour recevoir l'argent » : reconnaître le faux acheteur, vendre sans risque et réagir si c'est trop tard.","« J'ai payé, cliquez ici »",'Message',"J'ai réglé votre article. Entrez votre carte ici pour recevoir la somme : paiement-recu.example",
 ["Il veut sortir de la messagerie du site","Il envoie un lien pour « recevoir l'argent »","On vous demande un code ou le solde du compte"],
 ["Restez sur le site|Messages et paiement, tout se passe dedans.","Vérifiez dans l'app|Pas de vente affichée ? Pas de paiement.","Signalez l'acheteur|Puis bloquez-le."],
 ("Vous avez donné votre carte ?",[CARTE,"Contestez les paiements|Signalez à la banque chaque paiement inconnu.",PREUVES,"Prévenez le site|Vinted, Leboncoin… depuis leur aide officielle."]),
 [("Faut-il ma carte pour être payé ?","Pas sur un lien envoyé par un acheteur. Vos informations se donnent seulement dans les réglages du site."),("Il m'envoie une preuve de paiement. C'est sûr ?","Non, une capture se fabrique. Seul compte ce que vous voyez dans votre compte."),("Et pour une remise en main propre ?","Retrouvez-vous dans un lieu passant, et attendez de voir l'argent sur votre compte avant de donner l'objet.")],
 ['faux-colis','faux-conseiller-bancaire','vote-whatsapp-pirate']),
('faux-placement-crypto','Le placement miracle',"Faux placement et crypto : repérer l'arnaque","Gains garantis, conseiller charmant, vidéo de célébrité : reconnaître un faux placement, vérifier un site et réagir si vous avez versé.","Gains garantis ? C'est un piège.",'Publicité',"Investissez 250 € et touchez 3 000 € par mois, garanti sans risque.",
 ["Un gros gain « garanti »","Un conseiller qui vous relance sans cesse","Il faut payer pour récupérer votre argent"],
 ["Ne versez rien|Même une petite somme.","Vérifiez le nom|Sur les listes de abe-infoservice.fr. Absent de la liste noire ne veut pas dire fiable.","Demandez un avis|AMF Épargne Info Service : 01 53 45 62 00."],
 ("Vous avez déjà versé ?",["Arrêtez tout|Aucun « frais » ne vous rendra votre argent.",VIREMENT,PREUVES,PLAINTE]),
 [("Je vois mes gains sur leur site. Ils sont vrais ?","Sans doute pas. Ces chiffres peuvent être inventés pour vous faire verser plus."),("Une célébrité en parle en vidéo. C'est fiable ?","Non. Les visages et les voix se truquent avec une IA."),("Quelqu'un propose de récupérer mon argent. J'accepte ?","Non. C'est souvent une deuxième arnaque, qui vise les victimes de la première.")],
 ['arnaque-sentimentale','faux-conseiller-bancaire','voix-clonee-ia']),
('arnaque-sentimentale',"L'arnaque amoureuse","Arnaque sentimentale : les signes et quoi faire","Une belle rencontre en ligne, puis un problème d'argent ? Les signes d'une arnaque sentimentale, comment vérifier et où trouver de l'aide.","Il vous aime. Et il veut de l'argent.",'Message',"Je devais venir te voir mais je suis bloqué à l'aéroport. Peux-tu m'avancer 600 € ?",
 ["Vous ne vous êtes jamais vus","Un drame empêche chaque rencontre","L'argent arrive dans la conversation"],
 ["N'envoyez pas d'argent|Ni carte cadeau, ni crypto, ni papiers d'identité.","Cherchez ses photos|Une recherche par image montre souvent leur vrai propriétaire.","Parlez-en|À un proche. De l'extérieur, on voit mieux."],
 ("Vous avez déjà envoyé de l'argent ?",["Coupez le contact|Même s'il pleure ou menace.",VIREMENT,PREUVES,"Portez plainte|En ligne avec THESEE, sur service-public.gouv.fr, ou au commissariat.","Faites-vous aider|France Victimes : 116 006, gratuit, tous les jours."]),
 [("On s'est parlé en vidéo. C'est donc vrai ?","Pas forcément. Les vidéos aussi peuvent être truquées."),("J'ai honte d'en parler. Est-ce normal ?","Oui, et vous n'y êtes pour rien. Ces escrocs sont des professionnels. En parler, c'est déjà s'en sortir."),("Un proche est tombé dans le piège. Que dire ?","Écoutez sans juger. Proposez de vérifier ensemble, et d'attendre avant tout nouvel envoi.")],
 ['faux-placement-crypto','chantage-webcam','voix-clonee-ia']),
('faux-support-informatique','Le faux dépanneur',"« Ordinateur bloqué, appelez » : que faire ?","Une alerte virus bloque votre écran et affiche un numéro ? C'est le faux support technique. Comment fermer la page et réagir.","Écran bloqué : n'appelez pas.",'Alerte',"ALERTE VIRUS ! Votre ordinateur est bloqué. Appelez le support au numéro affiché.",
 ["Un numéro de téléphone à appeler","Une alarme ou une voix qui fait peur","On veut prendre la main à distance"],
 ["N'appelez pas|Une vraie alerte ne donne pas de numéro.","Fermez la page|Touche Échap ou F11, puis fermez. Sinon, redémarrez l'appareil.","Ne rouvrez pas la page|Refusez si le navigateur le propose."],
 ("Vous avez appelé ou payé ?",["Coupez internet|Puis désinstallez le logiciel de prise en main.",BANQUE,"Changez vos mots de passe|Depuis un autre appareil.",PREUVES,PLAINTE]),
 [("Ai-je vraiment un virus ?","Le plus souvent, non : c'est une simple page web. En cas de doute, lancez votre antivirus."),("C'était « Microsoft » au téléphone. Possible ?","Non. Microsoft n'affiche pas de numéro à appeler dans ses alertes."),("Cela arrive aussi sur téléphone ?","Oui. Fermez l'onglet, et n'installez rien.")],
 ['faux-conseiller-bancaire','chantage-webcam','faux-colis']),
('chantage-webcam','Le chantage à la webcam',"Mail « j'ai piraté votre webcam » : quoi faire ?","Un mail dit avoir une vidéo de vous et réclame de l'argent ? C'est presque toujours du bluff. Quoi faire, et qui peut aider.","« J'ai une vidéo de vous »",'Mail',"J'ai piraté votre webcam. Payez 900 € en bitcoin ou j'envoie la vidéo à vos contacts.",
 ["Aucune preuve dans le message","Un délai très court","Un paiement en bitcoin"],
 ["Ne payez pas|Sinon, il en demandera plus.","Ne répondez pas|Ce mail est envoyé à des milliers de gens.","Changez vos mots de passe|Surtout s'il en cite un vrai : il vient d'une fuite."],
 ("Il a vraiment des images de vous ?",["Ne payez pas|Payer n'arrête pas le chantage.",PREUVES,"Appelez le 3018|Gratuit, tous les jours de 9h à 23h, surtout pour les jeunes.","Portez plainte|C'est un délit, et vous êtes la victime."]),
 [("Il connaît mon mot de passe. Il m'a piraté ?","Pas forcément. Il l'a trouvé dans une ancienne fuite. Changez-le partout où vous l'utilisez."),("Le mail vient de ma propre adresse. Comment ?","L'adresse d'un expéditeur se falsifie. Cela ne prouve pas un piratage."),("J'ai déjà payé. Que faire ?","Contactez votre banque, gardez les preuves et portez plainte. Ne payez plus rien.")],
 ['arnaque-sentimentale','faux-support-informatique','faux-placement-crypto']),
]
N='\u00a0'
def fr(s): # espaces insécables
    s=re.sub(r' ([?!:;%€»])',N+r'\1',s);s=re.sub(r'« ','«'+N,s);s=re.sub(r'(\d) (?=\d)',r'\1'+N,s);return s
E=lambda s:html.escape(fr(s),quote=False)
A=lambda s:html.escape(fr(s))
TEL={'0 892 705 705':'0892705705','0 805 805 817':'0805805817','116 006':'116006','01 53 45 62 00':'0153456200','3018':'3018'}
SITE={'abe-infoservice.fr':'https://www.abe-infoservice.fr/','amendes.gouv.fr':'https://www.amendes.gouv.fr/','antai.gouv.fr':'https://www.antai.gouv.fr/','moncompteformation.gouv.fr':'https://www.moncompteformation.gouv.fr/','ameli.fr':'https://www.ameli.fr/','service-public.gouv.fr':'https://www.service-public.gouv.fr/'}
def riche(s):
    s=E(s)
    for t,n in TEL.items(): s=re.sub(r'(?<![\d])'+re.escape(fr(t))+r'(?!\d)',f'<a href="tel:{n}">{fr(t)}</a>',s)
    for t,l in SITE.items(): s=re.sub(r'(?<![\w./-])'+re.escape(t),f'<a href="{l}" target="_blank" rel="noopener">{t}</a>',s)
    return s
def visage(peur):
    y=35 if peur else 31;p=9 if peur else 15
    b='<ellipse cx="100" cy="153" rx="15" ry="19" fill="#fff"/>' if peur else '<path d="M74 144c14 17 38 17 52 0" stroke="#fff" stroke-width="8" stroke-linecap="round" fill="none"/>'
    return f'<svg class="face" viewBox="0 0 200 200" aria-hidden="true"><g class="bob"><path d="M100 6c58 0 92 38 92 96 0 56-34 92-92 92S8 158 8 102C8 44 42 6 100 6z" fill="#0d1512"/><g class="eyes"><circle cx="65" cy="88" r="{y}" fill="#fff"/><circle cx="135" cy="88" r="{y}" fill="#fff"/><circle cx="65" cy="88" r="{p}" fill="#0d1512"/><circle cx="135" cy="88" r="{p}" fill="#0d1512"/></g>{b}</g></svg>'
def tete(t,d,chemin,ld,up):
    u=U+chemin
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval' https://www.gstatic.com https://chacunsapart-app.fr https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' data: https://fonts.gstatic.com https://chacunsapart-app.fr; img-src 'self' data: blob: https:; connect-src 'self' https://*.googleapis.com https://*.firebaseio.com wss://*.firebaseio.com https://*.firebaseapp.com https://chacunsapart-app.fr https://*.gouv.fr https://cdn.jsdelivr.net; frame-src https://*.firebaseapp.com; worker-src 'self' blob:; manifest-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{A(t)}</title><meta name="description" content="{A(d)}">{ROBOTS}
<link rel="canonical" href="{u}">
<meta property="og:type" content="article"><meta property="og:site_name" content="Arnaque ou pas ?"><meta property="og:locale" content="fr_FR"><meta property="og:url" content="{u}"><meta property="og:title" content="{A(t)}"><meta property="og:description" content="{A(d)}"><meta property="og:image" content="{U}og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#4df0a4"><link rel="manifest" href="{up}manifest.webmanifest"><link rel="icon" href="{up}favicon.ico" sizes="any"><link rel="icon" href="{up}logo.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="stylesheet" href="{up}pages.css"><link rel="stylesheet" href="{up}arnaques/fiches.css"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace('</','<\\/')}</script>
<script>/* Appli installée : on reste dans la même fenêtre */
if(navigator.standalone||matchMedia('(display-mode: standalone)').matches)addEventListener('click',e=>{{const a=e.target.closest('a.btn[target]');if(a)a.removeAttribute('target')}},true)</script></head><body class="fiche">'''
nav=lambda up:f'<nav class="w"><a class="brand" href="{up}presentation/"><img src="{up}logo.svg" alt="" width="42" height="42">Arnaque ou pas{N}?</a><a class="btn small" href="{up}" target="_blank" rel="noopener">Ouvrir l\'appli</a></nav>'
def pied(up):return f'''<footer class="w">© 2026 Arnaque ou pas{N}?<br><a href="{up}arnaques/">Les arnaques courantes</a><a href="{up}presentation/">Présentation</a><a href="{up}mentions-legales/">Mentions légales</a><a href="{up}confidentialite/">Confidentialité</a><a href="{up}cgu/">CGU</a><a href="mailto:contact@chacunsapart-app.fr?subject=ARNAQUE%20OU%20PAS%20-%20Message">Contact</a></footer>
<script src="{up}orbe.js"></script><script src="{up}config.js"></script><script src="{up}compte.js"></script><script>CNT.add(['e_fiches'])</script></body></html>
'''
def fil(nom=None,chemin=''):
    l=[('Arnaque ou pas ?',U),('Les arnaques',U+'arnaques/')]+([(nom,U+chemin)] if nom else [])
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":fr(n),"item":x} for i,(n,x) in enumerate(l)]}
def etapes(l):
    o=''
    for x in l:
        a,b=x.split('|');o+=f'<li><h3>{E(a)}</h3><p>{riche(b)}</p></li>'
    return f'<ol class="et">{o}</ol>'
NOM={f[0]:f for f in F}
carte=lambda s,up:f'<a class="lien" href="{up}arnaques/{s}/"><small>{E(NOM[s][5])}</small><b>{E(NOM[s][1])}</b><i aria-hidden="true">→</i></a>'
for s,court,t,d,h1,canal,msg,signes,ref,(dt,de),faq,vois in F:
    assert len(fr(t))<=62,(s,len(t));assert 90<=len(d)<=165,(s,len(d));assert all(v in NOM and v!=s for v in vois)
    c=f'arnaques/{s}/';up='../../'
    ld=[{"@context":"https://schema.org","@type":"Article","headline":fr(t),"description":fr(d),"inLanguage":"fr","datePublished":JOUR,"dateModified":JOUR,"mainEntityOfPage":U+c,"image":U+"og-image.png","author":{"@type":"Organization","name":"Arnaque ou pas ?","url":U}},
        {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":fr(q),"acceptedAnswer":{"@type":"Answer","text":fr(a)}} for q,a in faq]},fil(court,c)]
    p=tete(t,d,c,ld,up)+f'''<header>{nav(up)}<div class="w haut"><div><h1>{E(h1)}</h1><div class="msg"><small>{E(canal)}</small><p>{E(msg)}</p></div></div>{visage(1)}</div></header>
<main><section><div class="w"><h2>3 signes</h2><ul class="signes">{''.join(f'<li>{E(x)}</li>' for x in signes)}</ul></div></section>
<section class="vert"><div class="w"><h2>Quoi faire{N}?</h2>{etapes(ref)}<div class="c"><a class="btn" href="{up}" target="_blank" rel="noopener">Vérifier mon message</a></div></div></section>
<section><div class="w"><div class="trop"><h2>{E(dt)}</h2>{etapes(de)}<div class="c"><a class="btn" href="{up}#{'whatsapp' if s=='vote-whatsapp-pirate' else 'secours'}" target="_blank" rel="noopener">{"Mon WhatsApp est piraté" if s=='vote-whatsapp-pirate' else "J'ai payé ou donné un code"}</a></div></div></div></section>
<section class="q"><div class="w faq"><h2>Vos questions</h2>{''.join(f'<details><summary>{E(q)}</summary><p>{riche(a)}</p></details>' for q,a in faq)}</div></section>
<section class="q"><div class="w"><h2>À voir aussi</h2><div class="liens">{''.join(carte(v,up) for v in vois)}</div></div></section></main>
'''+pied(up)
    (R/c).mkdir(parents=True,exist_ok=True);(R/c/'index.html').write_text(p)
t,d="Les arnaques du moment : les reconnaître et réagir","Faux colis, faux conseiller bancaire, voix copiée, vote WhatsApp… Les arnaques les plus courantes, leurs signes, et quoi faire. Gratuit."
up='../';p=tete(t,d,'arnaques/',[fil(),{"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"name":fr(f[1]),"url":f'{U}arnaques/{f[0]}/'} for i,f in enumerate(F)]}],up)+f'''<header class="ok">{nav(up)}<div class="w haut"><div><h1>Les arnaques courantes</h1><p class="lead">Touchez celle qui ressemble à la vôtre.</p></div>{visage(0)}</div></header>
<main><section><div class="w"><div class="liens">{''.join(carte(f[0],up) for f in F)}</div><div class="c"><p class="lead">Vous ne la trouvez pas{N}?</p><a class="btn" href="../" target="_blank" rel="noopener">Vérifier mon message</a></div></div></section></main>
'''+pied(up)
(R/'arnaques/index.html').write_text(p)
sm=(R/'sitemap.xml').read_text();sm=re.sub(r'  <url><loc>[^<]*/arnaques/.*\n','',sm)
sm=sm.replace('</urlset>',''.join(f'  <url><loc>{U}arnaques/{x}</loc><lastmod>{JOUR}</lastmod></url>\n' for x in ['']+[f[0]+'/' for f in F])+'</urlset>');(R/'sitemap.xml').write_text(sm)
ll=(R/'llms.txt').read_text();ll=re.sub(r'- \[[^\]]*\]\([^)]*/arnaques/.*\n','',ll)
ll=ll.replace('- [Confidentialité]',f'- [Les arnaques courantes]({U}arnaques/)\n'+''.join(f'- [{f[1]}]({U}arnaques/{f[0]}/)\n' for f in F)+'- [Confidentialité]');(R/'llms.txt').write_text(ll)
print(len(F),'fiches')
