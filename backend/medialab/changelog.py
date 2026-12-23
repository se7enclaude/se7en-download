"""What changed in each version, shown once after an update ("se7en has been updated")."""
from __future__ import annotations

CHANGES: dict[str, dict[str, list[str]]] = {
    "1.8.1": {
        "fr": ["Manette : elle est ignorée quand se7en n'est pas au premier plan. Jouer à un jeu ne change plus "
               "d'onglet et ne clique plus dans se7en ouvert derrière.",
               "Au retour dans se7en, une touche encore tenue ne déclenche rien tant qu'elle n'est pas relâchée."],
        "en": ["Gamepad: it is ignored when se7en is not the active window. Playing a game no longer switches tabs "
               "or clicks in se7en open behind it.",
               "Back in se7en, a button still held does nothing until it is released."],
    },
    "1.8.0": {
        "fr": ["Nouvelle interface façon console, la même famille que Seventh OS : nuit graphite, halo rouge "
               "qui monte du bas, titres Anton, touches en relief qui s'enfoncent au clic.",
               "L'élément choisi grossit et s'entoure d'un liseré rouge : tout se parcourt au clavier avec les "
               "flèches, Entrée pour valider, Échap pour revenir.",
               "Manette : croix ou stick pour se déplacer, A pour valider, B pour revenir, LB / RB pour changer "
               "d'onglet. Ctrl + Tab fait de même au clavier.",
               "Une barre en bas de l'écran rappelle les touches.",
               "Plus fluide : plus de flou derrière toute la fenêtre, animations plus courtes, transitions d'écran "
               "en glissé.",
               "Le thème sombre redevient celui par défaut ; le thème clair reste disponible dans Réglages."],
        "en": ["New console-style interface, the same family as Seventh OS: graphite night, a red glow rising from "
               "the bottom, Anton titles, raised keys that press in when clicked.",
               "The selected item grows and gets a red outline: everything can be reached with the arrow keys, "
               "Enter to confirm, Escape to go back.",
               "Gamepad: d-pad or stick to move, A to confirm, B to go back, LB / RB to switch tabs. "
               "Ctrl + Tab does the same on the keyboard.",
               "A strip at the bottom of the screen shows the keys.",
               "Smoother: no more blur behind the whole window, shorter animations, sliding screen transitions.",
               "The dark theme is the default again; the light theme is still available in Settings."],
    },
    "1.7.0": {
        "fr": ["Toute l'application a été relue : une soixantaine de bugs et de lenteurs corrigés.",
               "Téléchargement : la barre de progression va bien jusqu'à 100 %, une nouvelle tentative ne reprend "
               "plus le mauvais fichier, et un lien direct coupé par le réseau reprend tout seul là où il s'était arrêté.",
               "Découper (mode rapide) : l'extrait commence avec son image dès la première seconde, et le fondu ne "
               "coupe plus le son. Le mode précis garde le 10 bits / HDR.",
               "Convertir : un GIF long n'épuise plus la mémoire, les vidéos de téléphone gardent la bonne taille, "
               "« MP4 · H.265 » et « MP4 · AV1 » se font sans perte quand la source le permet, et un MP4 avec "
               "sous-titres passe en MKV.",
               "Sous-titres : une panne de la correction ne fait plus perdre la transcription, les vrais mots ne "
               "sont plus supprimés (« nous nous », « vous vous »), les accents des anciens fichiers sont gardés, "
               "et une modification faite pendant l'enregistrement n'est plus perdue.",
               "IA : les vidéos à cadence variable ne sont plus raccourcies, et les cartes AMD / Intel de plus de "
               "4 Go sont reconnues à leur vraie taille (traitement plus rapide).",
               "Interface plus fluide : la file, la page IA et le journal ne se redessinent plus en permanence. "
               "Échap ferme seulement la fenêtre du dessus, Ctrl+O et le collage ne touchent plus les pages cachées.",
               "Historique : bouton « Afficher les plus anciens » au-delà de 300 entrées, et le filtre par site "
               "se retire à nouveau.",
               "Ouvrir plusieurs fichiers d'un coup depuis l'Explorateur ne lance plus plusieurs se7en.",
               "Une mise à jour déjà téléchargée n'est plus perdue si la connexion tombe."],
        "en": ["The whole application was reviewed: about sixty bugs and slowdowns fixed.",
               "Download: the progress bar reaches 100%, a retry no longer picks up the wrong file, and a direct "
               "link cut by the network resumes on its own where it stopped.",
               "Cut (fast mode): the clip starts with its picture from the first second, and the fade no longer "
               "mutes the sound. Precise mode keeps 10-bit / HDR.",
               "Convert: a long GIF no longer runs out of memory, phone videos keep the right size, \"MP4 · H.265\" "
               "and \"MP4 · AV1\" are lossless when the source allows it, and an MP4 with subtitles converts to MKV.",
               "Subtitles: a failed correction no longer loses the transcript, real words are no longer removed, "
               "accents of older files are kept, and an edit made while saving is no longer lost.",
               "AI: variable frame rate videos are no longer shortened, and AMD / Intel cards above 4 GB are seen "
               "at their real size (faster processing).",
               "Smoother interface: the queue, the AI page and the log no longer redraw all the time. Escape only "
               "closes the top window; Ctrl+O and paste no longer reach hidden pages.",
               "History: \"Show older entries\" beyond 300 entries, and the site filter can be removed again.",
               "Opening several files at once from Explorer no longer starts several se7en.",
               "An update already downloaded is no longer lost when the connection drops."],
    },
    "1.6.1": {
        "fr": ["Corrigé : mettre en pause, annuler ou supprimer un téléchargement en streaming (HLS/DASH) ne le fait plus passer pour un échec, et il ne repart plus tout seul.",
               "Corrigé : une conversion « Convertir en » interrompue reprend sans retélécharger le fichier (plus de doublon).",
               "Les fichiers temporaires d'un téléchargement annulé sont supprimés, et les anciens installateurs de mise à jour sont nettoyés.",
               "Liens directs : le bon type de fichier est deviné (plus de « .bin »).",
               "Ajouter une playlist est instantané : les miniatures arrivent ensuite.",
               "Sous-titres : ton travail est enregistré avant la fermeture et avant l'export.",
               "La file d'attente est plus légère et plus fluide, même avec beaucoup de téléchargements."],
        "en": ["Fixed: pausing, cancelling or deleting a streamed download (HLS/DASH) no longer counts as a failure, and it no longer restarts on its own.",
               "Fixed: an interrupted \"Convert to\" resumes without downloading the file again (no more duplicate).",
               "Temporary files of a cancelled download are deleted, and old update installers are cleaned up.",
               "Direct links: the right file type is guessed (no more \".bin\").",
               "Adding a playlist is instant: thumbnails arrive afterwards.",
               "Subtitles: your work is saved before closing and before exporting.",
               "The queue is lighter and smoother, even with many downloads."],
    },
    "1.6.0": {
        "fr": ["Nouveau : « Convertir en », juste sous le lien. Choisissez MP3, M4A (AAC), OPUS, OGG, FLAC, WAV, ALAC, "
               "MP4, MKV, WEBM ou MOV, avec le débit ou la qualité, puis « Télécharger en MP3 » : sans passer par "
               "l'analyse, pour un ou plusieurs liens. Le choix est retenu.",
               "Les liens directs (fichiers vidéo ou audio) sont convertis eux aussi dans le format choisi.",
               "Composants : chacun affiche « À jour (version X, vérifié le …) » ou « Mise à jour disponible ». "
               "Un composant à jour n'est plus jamais retéléchargé, et se7en vous prévient quand une nouvelle "
               "version de yt-dlp, FFmpeg ou Deno sort (vérification toutes les 12 h).",
               "Corrigé : une mise à jour de FFmpeg ou de Deno était téléchargée mais pas utilisée.",
               "Corrigé : un ancien yt-dlp téléchargé pouvait masquer le yt-dlp plus récent fourni avec se7en.",
               "Corrigé : l'AAC donnait un fichier .m4a mal formé, illisible dans certains lecteurs.",
               "Corrigé : certains liens directs (Wikimedia Commons…) échouaient avec « HTTP 403 »."],
        "en": ["New: \"Convert to\", right under the link. Pick MP3, M4A (AAC), OPUS, OGG, FLAC, WAV, ALAC, MP4, MKV, "
               "WEBM or MOV, with the bitrate or quality, then \"Download as MP3\": no analysis needed, for one or "
               "many links. Your choice is remembered.",
               "Direct links (video or audio files) are converted to the chosen format too.",
               "Components: each one shows \"Up to date (version X, checked on …)\" or \"Update available\". A "
               "component that is up to date is never downloaded again, and se7en tells you when a new yt-dlp, "
               "FFmpeg or Deno version is out (checked every 12 h).",
               "Fixed: an FFmpeg or Deno update was downloaded but not used.",
               "Fixed: an old downloaded yt-dlp could hide the newer one shipped with se7en.",
               "Fixed: AAC produced a malformed .m4a file some players could not read.",
               "Fixed: some direct links (Wikimedia Commons…) failed with \"HTTP 403\"."],
    },
    "1.5.1": {
        "fr": ['Nouvelle animation de lancement : « le téléchargement », les lettres tombent une à une pendant que la barre monte à 100 %.'],
        "en": ['New launch animation: the letters drop one by one while the progress bar climbs to 100 %.'],
    },
    "1.5.0": {
        "fr": ["Nouveau : « Analyser tout le site ». La page est ouverte dans un vrai navigateur (sans compte ni "
               "cookie) : les vidéos chargées par JavaScript, les lecteurs dans des cadres et les flux HLS sont "
               "trouvés.",
               "L'analyse suit aussi les sous-pages et les dossiers du même site, avec une vraie progression et un "
               "bouton Annuler. Les vidéos sont groupées par page.",
               "Chaque vidéo est téléchargée avec la bonne page d'origine (Referer). Les flux protégés (DRM) sont "
               "signalés et ne sont pas téléchargés."],
        "en": ["New: \"Scan the whole site\". The page is opened in a real browser (no account, no cookie): videos "
               "loaded by JavaScript, players inside frames and HLS streams are found.",
               "The scan also follows the sub-pages and folders of the same site, with real progress and a Cancel "
               "button. Videos are grouped by page.",
               "Each video is downloaded with the right source page (Referer). Protected (DRM) streams are flagged "
               "and not downloaded."],
    },
    "1.4.0": {
        "fr": ["Nouveau : « Toutes les vidéos de la page ». se7en trouve chaque vidéo d'une page (lecteurs, "
               "fichiers, liens, lecteurs YouTube / Vimeo intégrés…) et les télécharge en une fois.",
               "Une page qu'aucun moteur ne reconnaît est maintenant parcourue automatiquement."],
        "en": ["New: \"All the videos on the page\". se7en finds every video of a page (players, files, links, "
               "embedded YouTube / Vimeo players…) and downloads them at once.",
               "A page no engine recognizes is now scanned automatically."],
    },
    "1.3.2": {
        "fr": ["Mises à jour plus sûres : si se7en est rouvert pendant l'installation, il est fermé puis relancé "
               "au lieu de bloquer la mise à jour (ce qui pouvait abîmer l'installation)."],
        "en": ["Safer updates: if se7en is reopened during the install, it is closed and reopened afterwards "
               "instead of blocking the update (which could damage the installation)."],
    },
    "1.3.1": {
        "fr": ["Nouvelle animation de lancement, en verre, sans son.",
               "Le champ où l'on colle le lien est corrigé : un seul cadre, le lien reste sur une ligne."],
        "en": ["New glass launch animation, without sound.",
               "The link field is fixed: a single frame, and the link stays on one line."],
    },
    "1.3.0": {
        "fr": ["Nouveau design « liquid glass » rouge : verre dépoli, grandes typos, nouvel écran d'accueil.",
               "Sur l'accueil, choisissez Vidéo, Audio ou Image avant de coller votre lien.",
               "Le thème sombre reste disponible dans Réglages › Général › Thème."],
        "en": ["New red \"liquid glass\" design: frosted glass, big type, a new home screen.",
               "On the home screen, pick Video, Audio or Image before pasting your link.",
               "The dark theme is still available in Settings › General › Theme."],
    },
    "1.2.2": {
        "fr": ["TikTok fonctionne à nouveau : les vidéos se téléchargent normalement."],
        "en": ["TikTok works again: videos download normally."],
    },
    "1.2.1": {
        "fr": ["Les mises à jour automatiques fonctionnent à nouveau : les prochaines versions s'installeront "
               "toutes seules."],
        "en": ["Automatic updates work again: the next versions will install themselves."],
    },
    "1.2.0": {
        "fr": [
            "Nouvel onglet Sous-titres : transcription automatique, détection de la langue, correction du français "
            "et traduction naturelle dans plus de 100 langues.",
            "Éditeur complet : texte, minutages, frise, fusion, découpe, recherche / remplacement, annuler / rétablir.",
            "9 styles prêts à l'emploi (Netflix, YouTube, TikTok, Cinématique…) et des animations (karaoké, "
            "mot par mot, machine à écrire…).",
            "Export SRT, VTT, ASS, TXT ou vidéo avec les sous-titres incrustés, sans perte de qualité.",
            "Tout fonctionne sur votre PC ; une clé Claude optionnelle (Réglages) donne une qualité maximale.",
            "Une fenêtre prévient désormais au lancement quand une mise à jour est disponible.",
        ],
        "en": [
            "New Subtitles tab: automatic transcription, language detection, text correction and natural "
            "translation into 100+ languages.",
            "Full editor: text, timings, timeline, merge, split, find / replace, undo / redo.",
            "9 ready-made styles (Netflix, YouTube, TikTok, Cinematic…) and animations (karaoke, word by word, "
            "typewriter…).",
            "Export to SRT, VTT, ASS, TXT or a video with burned-in subtitles, without quality loss.",
            "Everything runs on your PC; an optional Claude key (Settings) gives the best quality.",
            "A window now tells you at launch when an update is available.",
        ],
    },
}


def since(previous: str, current: str) -> dict[str, list[str]]:
    """Everything that changed after ``previous`` up to ``current``, newest first ("older": since before 1.2)."""
    from .updater import is_newer, parse_version
    out: dict[str, list[str]] = {}
    for v in sorted(CHANGES, key=parse_version, reverse=True):
        if is_newer(v, current):
            continue
        if previous != "older" and not is_newer(v, previous):
            continue
        for lang, items in CHANGES[v].items():
            out.setdefault(lang, []).extend(items)
    return out
