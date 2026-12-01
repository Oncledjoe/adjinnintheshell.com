"""Génère le site statique d'A Djinn In The Shell (français à la racine, anglais dans en/).
Pour mettre un lien en ligne : remplir LIENS ci-dessous et relancer ce script.
"""
import os

LIENS = {           # vide = bouton « Bientôt »
    'itch': '',
    'play': '',
    'player2': '',
}
CONTACT = 'contact@adjinnintheshell.com'
MAJ = {'fr': '1er décembre 2026', 'en': 'December 1, 2026'}

T = {
 'fr': dict(
  dossier='', racine='', autre='en/', autre_nom='EN', nom_langue='FR',
  titre_page='La Reine des Preuves — A Djinn In The Shell',
  description="La Reine des Preuves : un jeu d'interrogatoire gratuit. Trente minutes pour obtenir l'aveu, avec vos propres mots.",
  sous_titre='', accroche="Il vient de perdre sa femme.<br>Ou il l'a tuée.",
  video='assets/bande-annonce-fr.mp4', video_label='Bande-annonce de La Reine des Preuves',
  b_itch=('TÉLÉCHARGER SUR', 'itch.io'), b_play=('DISPONIBLE SUR', 'Google Play'), b_p2=('JOUER AVEC', 'Player2'), bientot='BIENTÔT SUR',
  p1="Vous êtes le bleu. Derrière la vitre, Gigi, votre cheffe, vous observe. En face de vous, un homme en garde à vue. Vous avez trente minutes pour obtenir l'aveu.",
  p2="Pas de choix multiples : vous posez vos questions avec vos propres mots, et le gardé à vue, joué par une intelligence artificielle, vous répond. Chaque réponse finit au procès-verbal. À la fin, le procureur juge votre procédure.",
  r=[('30 min', 'par interrogatoire'), ('Gratuit', 'sans pub ni achat'), ('Français', 'PC et Android')],
  conf='Politique de confidentialité', conf_url='confidentialite.html',
  ml='Mentions légales', ml_url='mentions-legales.html',
  pied='Pied de page', retour="Retour à l'accueil",
 ),
 'en': dict(
  dossier='en/', racine='../', autre='../', autre_nom='FR', nom_langue='EN',
  titre_page='La Reine des Preuves (The Queen of Evidence) — A Djinn In The Shell',
  description='La Reine des Preuves (The Queen of Evidence): a free interrogation game. Thirty minutes to get a confession, in your own words.',
  sous_titre='The Queen of Evidence', accroche='He just lost his wife.<br>Or he killed her.',
  video='assets/trailer-en.mp4', video_label='Trailer of La Reine des Preuves, with English subtitles',
  b_itch=('DOWNLOAD ON', 'itch.io'), b_play=('GET IT ON', 'Google Play'), b_p2=('PLAY WITH', 'Player2'), bientot='COMING SOON TO',
  p1='You are the rookie. Behind the one-way glass, Gigi, your boss, is watching. Across the table sits a man in police custody. You have thirty minutes to get a confession.',
  p2='No multiple choice: you ask your questions in your own words, and the suspect, played by an artificial intelligence, answers. Every answer goes on the official record. At the end, the prosecutor judges your procedure.',
  r=[('30 min', 'per interrogation'), ('Free', 'no ads, no purchases'), ('French', 'for now · PC and Android')],
  conf='Privacy policy', conf_url='privacy.html',
  ml='Legal notice', ml_url='legal.html',
  pied='Footer', retour='Back to home page',
 ),
}

def tete(L, titre, description, chemin_autre):
    t = T[L]; r = t['racine']
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="La Reine des Preuves">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://adjinnintheshell.com/assets/salle.webp">
<link rel="alternate" hreflang="{'en' if L == 'fr' else 'fr'}" href="{chemin_autre}">
<link rel="icon" href="{r}assets/favicon.png">
<link rel="apple-touch-icon" href="{r}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{r}assets/style.css">
</head>
<body>
<header class="col">
<a class="studio" href="{r}{t['dossier'] if L == 'en' else ''}">
<img src="{r}assets/chat.webp" alt="" width="44" height="44">
<span class="nom">A DJINN <small>IN THE</small> SHELL</span>
</a>
<nav class="langue" aria-label="Langue / Language"><a href="#" aria-current="true">{t['nom_langue']}</a> · <a href="{chemin_autre}" hreflang="{'en' if L == 'fr' else 'fr'}">{t['autre_nom']}</a></nav>
</header>
'''

def pied(L):
    t = T[L]
    return f'''<footer class="col">
<div class="studio"><img src="{t['racine']}assets/chat.webp" alt="" width="32" height="32"><span>© 2026 A Djinn In The Shell</span></div>
<nav aria-label="{t['pied']}">
<a href="mailto:{CONTACT}">{CONTACT}</a>
<a href="{t['conf_url']}">{t['conf']}</a>
<a href="{t['ml_url']}">{t['ml']}</a>
</nav>
</footer>
</body>
</html>
'''

def bouton(t, cle, textes, plein=False):
    url = LIENS[cle]
    if not url:
        return f'<span class="bouton bientot" aria-disabled="true"><span class="petit">{t["bientot"]}</span><span class="grand">{textes[1]}</span></span>'
    return f'<a class="bouton{" plein" if plein else ""}" href="{url}"><span class="petit">{textes[0]}</span><span class="grand">{textes[1]}</span></a>'

def accueil(L):
    t = T[L]; r = t['racine']
    sous = f'<p class="sous-titre">{t["sous_titre"]}</p>' if t['sous_titre'] else ''
    rep = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in t['r'])
    return tete(L, t['titre_page'], t['description'], t['autre']) + f'''<main class="col">
<section class="titre">
<h1>LA <span class="r">R</span>EINE DES <span class="r">P</span>REUVES</h1>
{sous}
<p class="accroche">{t['accroche']}</p>
</section>
<section class="video" aria-label="{t['video_label']}">
<video controls preload="none" playsinline poster="{r}assets/salle.webp" aria-label="{t['video_label']}">
<source src="{r}{t['video']}" type="video/mp4">
</video>
</section>
<section class="jouer">
{bouton(t, 'itch', t['b_itch'], plein=True)}
{bouton(t, 'play', t['b_play'])}
{bouton(t, 'player2', t['b_p2'])}
</section>
<section class="texte etroit">
<p>{t['p1']}</p>
<p>{t['p2']}</p>
</section>
<section class="repere etroit">{rep}</section>
</main>
''' + pied(L)

DOCS = {
 ('fr', 'confidentialite.html', 'en/privacy.html'): ('Politique de confidentialité', f'''
<p>Cette politique couvre le site adjinnintheshell.com et le jeu <i>La Reine des Preuves</i> (PC et Android), édités par A Djinn In The Shell. Pour toute question : <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<h2>En bref</h2>
<p>Nous ne collectons aucune donnée personnelle. Pas de compte chez nous, pas de publicité, pas de mesure d'audience, pas de cookie.</p>
<h2>Le site</h2>
<p>Le site n'utilise aucun cookie ni outil de statistiques. Les polices et la bande-annonce sont hébergées sur le site lui-même. L'hébergeur, GitHub, peut enregistrer des données techniques de connexion (comme l'adresse IP) pour la sécurité de son service, selon sa propre <a href="https://docs.github.com/fr/site-policy/privacy-policies/github-general-privacy-statement">déclaration de confidentialité</a>.</p>
<h2>Le jeu</h2>
<p><b>Ce que vous écrivez.</b> Le gardé à vue et les autres personnages sont joués par une intelligence artificielle. Pour qu'ils vous répondent, vos questions et le contenu de l'audition sont envoyés au service d'IA que vous choisissez : Player2 par défaut, ou un autre fournisseur (par exemple OpenRouter) si vous saisissez votre propre clé. Ce service traite ces textes selon sa propre politique de confidentialité, que nous vous invitons à consulter. Ces textes ne nous sont jamais transmis. N'écrivez pas d'informations personnelles réelles dans vos questions.</p>
<p><b>Player2.</b> Si vous jouez avec Player2, le jeu lui signale régulièrement qu'une partie est en cours, pour mesurer le temps de jeu (qui sert à répartir les revenus de Player2 entre les créateurs). La connexion à Player2 se fait sur le site de Player2 ; le jeu ne garde que la clé d'accès qu'il lui remet.</p>
<p><b>Sur votre appareil.</b> Vos réglages, votre progression et, le cas échéant, votre clé d'accès restent sur votre appareil. Rien de tout cela ne nous est envoyé.</p>
<p><b>Signaler un contenu.</b> Le bouton « Signaler un contenu » ouvre votre messagerie avec un courriel prérempli contenant les derniers échanges de la partie. Rien n'est envoyé sans votre action. Nous utilisons ces signalements uniquement pour corriger le jeu, puis nous les supprimons.</p>
<h2>Public</h2>
<p>Le jeu traite d'enquêtes criminelles et de sujets graves. Il ne s'adresse pas aux enfants.</p>
<h2>Vos droits</h2>
<p>Comme nous ne détenons aucune donnée sur vous, il n'y a rien à consulter, corriger ou effacer chez nous, hormis un courriel que vous nous auriez envoyé : écrivez-nous pour qu'il soit supprimé. Pour les textes envoyés à un service d'IA, adressez-vous à ce service. Vous pouvez aussi saisir la CNIL (<a href="https://www.cnil.fr">cnil.fr</a>).</p>
'''),
 ('en', 'privacy.html', '../confidentialite.html'): ('Privacy policy', f'''
<p>This policy covers the adjinnintheshell.com website and the game <i>La Reine des Preuves</i> (PC and Android), published by A Djinn In The Shell. Questions: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<h2>In short</h2>
<p>We do not collect any personal data. No account with us, no ads, no analytics, no cookies.</p>
<h2>The website</h2>
<p>The website uses no cookies and no analytics tools. Fonts and the trailer are hosted on the site itself. The host, GitHub, may log technical connection data (such as IP addresses) to keep its service secure, under its own <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">privacy statement</a>.</p>
<h2>The game</h2>
<p><b>What you type.</b> The suspect and the other characters are played by an artificial intelligence. So that they can answer, your questions and the content of the interrogation are sent to the AI service you choose: Player2 by default, or another provider (such as OpenRouter) if you enter your own key. That service processes these texts under its own privacy policy, which we invite you to read. These texts are never sent to us. Do not type real personal information in your questions.</p>
<p><b>Player2.</b> If you play with Player2, the game regularly tells Player2 that a session is running, to measure playtime (used to share Player2's revenue among creators). You sign in to Player2 on Player2's own website; the game only keeps the access key it receives.</p>
<p><b>On your device.</b> Your settings, your progress and, where applicable, your access key stay on your device. None of it is sent to us.</p>
<p><b>Report content.</b> The "Signaler un contenu" (report content) button opens your email app with a prefilled message containing the latest exchanges of your session. Nothing is sent unless you send it. We use these reports only to fix the game, then delete them.</p>
<h2>Audience</h2>
<p>The game deals with criminal investigations and serious subjects. It is not intended for children.</p>
<h2>Your rights</h2>
<p>Since we hold no data about you, there is nothing to access, correct or erase on our side, except an email you may have sent us: write to us and we will delete it. For texts sent to an AI service, contact that service. You may also lodge a complaint with the French data protection authority, the CNIL (<a href="https://www.cnil.fr">cnil.fr</a>).</p>
'''),
 ('fr', 'mentions-legales.html', 'en/legal.html'): ('Mentions légales', f'''
<h2>Éditeur</h2>
<p>A Djinn In The Shell, studio indépendant. Le site est édité par une personne physique à titre non professionnel ; conformément à l'article 6, III, 2 de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique, son identité a été communiquée à l'hébergeur.</p>
<p>Contact : <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<h2>Hébergeur</h2>
<p>GitHub, Inc. (service GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis — <a href="https://github.com">github.com</a></p>
<h2>Propriété intellectuelle</h2>
<p>Les textes, images, sons et vidéos de ce site et du jeu <i>La Reine des Preuves</i> appartiennent à A Djinn In The Shell, sauf mention contraire. Toute reproduction sans autorisation est interdite.</p>
<h2>Données personnelles</h2>
<p>Voir la <a href="confidentialite.html">politique de confidentialité</a>.</p>
'''),
 ('en', 'legal.html', '../mentions-legales.html'): ('Legal notice', f'''
<h2>Publisher</h2>
<p>A Djinn In The Shell, an independent studio. This website is published by a private individual on a non-professional basis; in accordance with article 6, III, 2 of French law no. 2004-575 of June 21, 2004, their identity has been provided to the host.</p>
<p>Contact: <a href="mailto:{CONTACT}">{CONTACT}</a></p>
<h2>Host</h2>
<p>GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, United States — <a href="https://github.com">github.com</a></p>
<h2>Intellectual property</h2>
<p>The texts, images, sounds and videos of this website and of the game <i>La Reine des Preuves</i> belong to A Djinn In The Shell unless stated otherwise. Any reproduction without permission is prohibited.</p>
<h2>Personal data</h2>
<p>See the <a href="privacy.html">privacy policy</a>.</p>
'''),
}

def doc(L, fichier, autre, titre, corps):
    t = T[L]
    return tete(L, f'{titre} — A Djinn In The Shell', t['description'], autre) + f'''<main class="col doc">
<div class="etroit">
<p><a href="./">← {t['retour']}</a></p>
<h1>{titre}</h1>
<p class="maj">{'Mise à jour : ' if L == 'fr' else 'Last updated: '}{MAJ[L]}</p>
{corps}
</div>
</main>
''' + pied(L)

ici = os.path.dirname(os.path.abspath(__file__))
def ecrire(chemin, texte):
    with open(os.path.join(ici, chemin), 'w', encoding='utf-8') as f: f.write(texte)
ecrire('index.html', accueil('fr'))
ecrire('en/index.html', accueil('en'))
for (L, fichier, autre), (titre, corps) in DOCS.items():
    ecrire(('en/' if L == 'en' else '') + fichier, doc(L, fichier, autre, titre, corps))
print('site généré')
