# Mind Doodles: chaîne YouTube « psychologie expliquée » en bonhommes bâtonnets

**Niche :** la psychologie et le comportement humain expliqués simplement (*« Why your brain does that »*), en anglais, illustrés avec un personnage bâtonnet à tête ronde (**Max**).
**Format :** vidéos de 15 à 18 min composées uniquement d'images, avec un zoom lent sur chaque image, une voix off, une musique douce, des sous-titres et des chapitres. Chaque vidéo longue donne 3 Shorts.

---

## 1. Produire une vidéo

```bash
pip install kokoro-onnx soundfile pillow numpy scipy
python engine/build.py videos/001-procrastination --preview   # planche des images uniquement (rapide)
python engine/build.py videos/001-procrastination             # vidéo complète + Shorts
```

Les fichiers sont générés dans `videos/<slug>/output/` :

| Fichier | Rôle |
|---|---|
| `<slug>.mp4` | vidéo 1080p 30 fps, son normalisé à −14 LUFS (la norme YouTube) |
| `thumbnail.png` | miniature 1280×720 |
| `<slug>.en.srt` | sous-titres anglais, à envoyer sur YouTube (bon pour le référencement et l'accessibilité) |
| `upload.md` | **kit de mise en ligne** : 3 titres, description avec chapitres et sources, tags, réglages, commentaire épinglé |
| `short1-…mp4` (×3) | Shorts verticaux 1080×1920 avec sous-titres incrustés |
| `contact_sheet.jpg` | aperçu de toutes les images |

Pour une nouvelle vidéo, copie `videos/001-procrastination/script.py`. Chaque scène s'écrit ainsi :
`s("narration", lambda c: (figure(c, ...), caption(c, "..."), ...))`.
Le moteur de dessin est dans `engine/draw.py` : 35 poses, 25 expressions, des accessoires et une soixantaine d'objets.

> **Tu veux remplacer la voix de synthèse par ta propre voix ? (recommandé, voir §3)**
> Enregistre chaque phrase. Le fichier `build/timeline.json` donne le timing de chaque scène.
> Tu peux aussi enregistrer toute la narration d'un coup : je pourrai adapter le moteur pour caler les images sur ton audio.

---

## 2. Plan de croissance : rapide **et** prudent

### Ce qui fait décoller une chaîne neuve
YouTube montre d'abord chaque vidéo à un petit groupe de personnes. Si elles **cliquent** (CTR) et **restent** (rétention), la vidéo est proposée à un groupe plus large. La niche aide, mais ce sont ces deux chiffres qui décident.

| Levier | Ce qui est déjà en place | Ce que tu fais |
|---|---|---|
| Miniature | personnage expressif, 3 mots, couleurs vives | Tester 2 versions avec « Test & Compare » dès la vidéo 3 |
| Titre | 3 variantes dans `upload.md` | Prendre la n°1 |
| Accroche (0–30 s) | entrée directe dans une situation vécue, promesse de la suite (« stick around for strategy #1 ») | — |
| Rétention | une nouvelle image toutes les 5 à 8 s, zoom permanent, chapitres, « relances » en cours de vidéo | Regarder la courbe de rétention dans Analytics après 48 h |
| Recherche | sujets que les gens tapent déjà dans YouTube (« why do I procrastinate »), sous-titres .srt, chapitres | Uploader le .srt |
| Shorts | 3 Shorts par vidéo | En publier 1 tous les 2 jours entre deux vidéos longues |

### Calendrier conseillé (les 90 premiers jours)
- **1 vidéo longue par semaine**, le même jour (mardi, mercredi ou jeudi, vers 20 h–22 h heure de Paris = après-midi aux États-Unis).
- **3 Shorts par semaine**, tirés de la vidéo longue de la semaine.
- **Semaines 1 à 4 :** sujets à forte recherche (procrastination, overthinking, anxiety, habits…).
- **Semaines 5 à 12 :** on double sur le format qui marche le mieux (voir Analytics : CTR > 5 %, durée moyenne de visionnage > 35 %).
- **Monétisation (YPP) :** 1 000 abonnés + 4 000 h de visionnage sur 12 mois, **ou** 1 000 abonnés + 10 M de vues Shorts sur 90 jours. Avec des vidéos de 15 min, 4 000 h représentent environ 16 000 vues complètes : c'est atteignable en 3 à 6 mois si une ou deux vidéos décollent.

### 🛡️ Les règles anti-blocage (à respecter absolument)
Les règles de YouTube sur le **« contenu non authentique »** (produit en masse ou répétitif) visent exactement les chaînes automatisées. Voici comment s'en protéger :

1. **Chaque script est unique et sourcé** (de vraies études, citées dans la description). Jamais de texte recyclé ni de modèle « à trous ».
2. **Les visuels sont faits pour chaque phrase**, pas un même diaporama réutilisé.
3. **Un personnage récurrent (Max) et une ligne éditoriale claire** : ça donne l'identité d'une vraie chaîne.
4. **La voix de synthèse est signalée** dans la description (transparence). La case « contenu altéré ou synthétique » concerne le contenu réaliste : des dessins ne sont pas concernés, mais l'honnêteté protège. **Ta vraie voix reste le meilleur atout**, pour l'algorithme comme pour la validation de la monétisation.
5. **Musique 100 % originale**, générée par le code : aucune réclamation Content ID possible. Pas de musique ni d'extraits trouvés sur internet.
6. **Jamais de faux engagement** : pas d'achat de vues, d'abonnés ou de likes, pas de « sub4sub », pas de bots. C'est la cause n°1 de suppression de chaîne.
7. **Rythme régulier mais humain** : pas 5 vidéos par jour. 1 vidéo longue et 3 Shorts par semaine est un rythme sain.
8. **« Conçu pour les enfants » : NON.** Le public est adulte ou adolescent. Cocher « oui » supprime les commentaires et coupe les recommandations.
9. **Santé mentale** : rester éducatif, ne jamais donner de diagnostic, toujours renvoyer vers un professionnel (déjà présent dans le script et la description).
10. **Répondre aux commentaires** les premières 24 h : ça booste l'engagement et montre une présence humaine.

### Mise en route de la chaîne (une seule fois)
- Nom : **Mind Doodles** (vérifie que @MindDoodles est libre ; sinon @MindDoodlesTV ou @TheMindDoodles).
- Photo de profil : Max en gros plan sur fond jaune. Bannière : Max et des icônes de psychologie (je peux te les générer).
- Description de chaîne : *« Psychology explained with stick figures. Why your brain does the weird things it does — and how to use that knowledge to live better. New video every week. »*
- Vérifier la chaîne par téléphone : ça débloque les miniatures personnalisées et les vidéos de plus de 15 min. **À faire avant le premier upload.**
- Pays : États-Unis ou Royaume-Uni n'est **pas** nécessaire. Laisse ton vrai pays : mentir là-dessus pose problème au moment de la monétisation.

---

## 3. Les 20 prochains sujets (à forte recherche et grand public)

1. Why You Overthink Everything (And How to Stop)
2. Why Your Brain Remembers Embarrassing Moments at 3 AM
3. The Psychology of Bad Habits — and How to Actually Break Them
4. Why You Feel Tired All the Time (Even After Sleeping)
5. Why Some People Are Always Late
6. The Spotlight Effect: Nobody Is Watching You as Much as You Think
7. Why We Doomscroll
8. The Dunning-Kruger Effect Explained
9. Why You Can't Focus Anymore
10. The Psychology of Loneliness
11. Why Smart People Make Dumb Decisions (Cognitive Biases)
12. Why You Compare Yourself to Others
13. How Your Brain Decides Who You Like
14. Why Breaking Up Hurts Like Physical Pain
15. The Psychology of Confidence
16. Why We Fear Change
17. Why Bad Memories Stick More Than Good Ones (Negativity Bias)
18. Impostor Syndrome Explained
19. Why Money Doesn't Make You Happy (Until It Does)
20. The Science of Motivation: Why It Disappears

---

## Licences
- Polices : Patrick Hand et Luckiest Guy (SIL Open Font License, voir `assets/fonts/`).
- Voix : Kokoro-82M (Apache 2.0, utilisation commerciale autorisée).
- Tous les dessins et la musique sont générés par ce dépôt.
