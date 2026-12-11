# Carry — culture finance

Web app installable (PWA). Tout tient dans `index.html`. Le contenu hebdomadaire (marché, fiches, deals, oral) est dans `weekly.json` ; les leçons complètes de l'onglet « Cours » sont dans `lessons.json`. Les deux sont chargés au démarrage. Validation : `python3 tools/check_content.py` (doit afficher OK).

## Mise à jour hebdomadaire de `weekly.json`

Chaque semaine, on remplace `weekly.json` par une version qui **reprend tout le contenu existant** et ajoute celui de la semaine. Les ajouts ne sont jamais supprimés, pour que la progression des utilisateurs reste valable.

```
{
  "date": "AAAA-MM-JJ",            // date de la mise à jour (sert à détecter la nouveauté)
  "label": "29 novembre 2026",
  "title": "Titre de la carte Marché",
  "market": [[libellé, valeur, explication courte], ...],   // 4 à 6 chiffres sourcés, remplacés chaque semaine
  "sources": ["source 1", "source 2"],
  "cards": [[collection, niveau 1-3, titre, récit, à retenir, question, [4 options], index bonne réponse, explication, "id-unique"]],
  "deals": [[année, titre, récit, leçon, question, [4 options], index, explication, tag, "id-unique"]],
  "oral":  [[catégorie, niveau, question, réponse modèle (\n = ligne), piège, "id-unique"]]
}
```

- Collections possibles : lbo, fonds, dette, valo, compta, ma, corp, fr, taux, secteurs.
- Identifiants : `wAAAA-SS-n` pour les fiches, `wAAAA-SS-dn` pour les deals, `wAAAA-SS-on` pour l'oral (SS = numéro de semaine ISO).
- Chaque semaine : actualiser `market`, ajouter 3 fiches, 3 à 5 deals récents (France / Europe en priorité) et 2 questions d'oral sur l'actualité. Chaque chiffre doit venir d'une source vérifiée et datée.

## Leçons : `lessons.json`

Onglet « Cours » : des leçons complètes (15-20 min, cours puis exercices), dans l'ordre d'un programme. Une leçon est validée à 70 % de bonnes réponses, ce qui débloque la suivante du module. Les exercices rejoignent la pile de révision espacée (identifiants dérivés : `L-<id leçon>-<index>`, donc **ne jamais réordonner ni supprimer les exercices d'une leçon publiée** ; on peut corriger un texte).

```
{
 "version": "AAAA-MM-JJ",          // à mettre à jour à chaque ajout (déclenche le rechargement)
 "modules": [{"id": "compta", "n": "Nom", "d": "Description courte", "col": "#c2410c"}, ...],   // ordre d'affichage
 "lessons": [ <leçon>, ... ]
}
```

### Format d'une leçon
{
 "id": "<module>-<n>",            // ex. "compta-1"
 "module": "compta" | "valo" | "lbo",
 "n": <entier>,                    // rang dans le module
 "titre": "…",                    // court
 "sous": "…",                     // accroche d'une phrase
 "duree": 18,                      // minutes estimées (lecture + exos), 15 à 20
 "niveau": 1|2|3,                  // 1 base, 2 entretien, 3 avancé
 "objectifs": ["…", "…", "…"],    // 3-4 objectifs « À la fin, tu sauras… »
 "sections": [ { "h": "Titre de section", "b": [ <blocs> ] }, … ],   // 5 à 9 sections
 "retenir": ["…"],                // 5-8 points de synthèse
 "entretien": [ {"q": "question type d'entretien", "r": "réponse modèle, 3-6 phrases"} ],  // 2-3
 "exos": [ <exercices> ]           // 8 à 12
}
Blocs possibles dans "b" :
 - "texte"                                   paragraphe ; **gras** autorisé (rien d'autre comme markdown)
 - {"ul": ["…","…"]} / {"ol": ["…"]}         listes
 - {"formule": "VE = Valeur des titres + Dette nette"}
 - {"table": {"cols": ["…","…"], "rows": [["…","…"], …]}}   toutes les cellules sont des chaînes
 - {"ex": {"t": "Exemple chiffré : …", "l": ["étape 1 …", "étape 2 …"]}}   exemple résolu pas à pas
 - {"warn": "…"}                              piège fréquent / erreur à éviter
 - {"note": "…"}                              encadré « en pratique » / culture / ce que disent les pros
 - {"def": ["Terme", "définition"]}
Exercices :
 - {"t":"qcm","q":"…","o":["A","B","C","D"],"a":<0-3>,"e":"explication détaillée"}   (4 options distinctes et plausibles ; varie la position de la bonne réponse)
 - {"t":"num","q":"énoncé avec toutes les données","r":<nombre>,"tol":<tolérance absolue>,"u":"M€|%|x|ans|…","e":"solution détaillée avec le calcul"}
   r est exprimé dans l'unité u (12,5 % → r = 12.5, u = "%"). Tolérance raisonnable pour un calcul à la main (arrondis). Au moins 4 exercices "num" par leçon quand le sujet s'y prête, et des cas un peu plus durs en fin de série (mini-cas en plusieurs étapes).

### Exigences de qualité
- Une vraie leçon de manuel : intuition d'abord, puis mécanique précise, définitions, au moins 2 exemples chiffrés résolus pas à pas (avec des chiffres cohérents et vérifiés), les pièges, et le lien avec le métier (comment c'est utilisé en PE / M&A, ce qu'on attend en entretien). 2 200 à 3 200 mots dans "sections" (le validateur refuse moins de 1 800).
 - Progressif : on part de zéro sur la notion mais on va jusqu'au niveau attendu en entretien de stage PE / M&A (et un peu au-delà en fin de leçon).
 - Tous les exercices doivent pouvoir être résolus avec le contenu de la leçon (et des leçons précédentes du programme). Vérifie chaque calcul (fais-le en Python si besoin). Aucune ambiguïté sur l'unité ou l'arrondi attendu.
 - Contexte français : vocabulaire français d'abord (avec le terme anglais entre parenthèses quand il est d'usage en entretien), euros, normes françaises/IFRS quand c'est pertinent, exemples d'entreprises ou de deals réels uniquement pour des faits stables et bien établis (pas de chiffres de marché actuels : ils changent, ils sont gérés ailleurs dans l'app). Si tu n'es pas sûr d'un fait, ne l'écris pas.
 - Style : clair, direct, tutoiement, phrases courtes, nombres au format français (1 250 M€, 7,5 %, 6,0x). Pas d'emoji. Pas de citation longue.
 - JSON valide UTF-8, guillemets typographiques ou apostrophes à l'intérieur des chaînes OK (échappe les guillemets droits).

### Mise à jour hebdomadaire des leçons
- Chaque semaine : ajouter **3 leçons** à la suite du programme ci-dessous (dans l'ordre), sans jamais modifier les identifiants ni l'ordre des exercices des leçons existantes. Ajouter le module dans `modules` quand on entame un nouveau module (couleur indiquée). Mettre à jour `version`.
- Cocher les leçons ajoutées dans le programme ci-dessous (`[x]`).
- Valider avec `python3 tools/check_content.py`.

## Atelier technique (dans `index.html`)

L'atelier entraîne la technique en trois temps : **à savoir par cœur** (cartes), **mémoriser** (cartes à retourner, en révision espacée), **mobiliser** (exercices chiffrés générés à l'infini).

- `const ATEL=[…]` : un thème = `{id, n (nom), col (couleur), d (description), cards: [[recto, verso] × 8], drills: [générateurs]}`.
- Un générateur reçoit `(r, ri, pk)` (aléa, entier aléatoire inclusif, choix dans une liste) et renvoie `{t: question, data: [[libellé, valeur]], a: réponse, tol, u: unité ("%", "x", "M€", "€", "ans", "jours", "M", ""), k: [indices des cartes liées], sol: correction HTML}`. Toutes les données utiles doivent être affichées dans `data` ; si la réponse peut être négative, la question doit dire « avec le signe ».
- Exercices supplémentaires : `ATX`, `ATX2`, `ATX3` (ajoutés aux thèmes par `id`).
- `CHAINS` : cas enchaînés (chaque étape a la même forme qu'un exercice, plus `tt` = thème).
- `ATG` : regroupement des thèmes par parcours ; `PARC` : parcours technique en 4 semaines ; `LATEL` / `LMOD` : thème d'atelier associé à chaque leçon ou module.
- Progression : `st.atel[id] = {n, ok, best, t}`, `st.atmix`, `st.atchain` (fusionnés par la synchronisation). Les cartes sont des questions `K-<thème>-<i>` dans `st.q`.
- Ajouter un thème : l'insérer à la fin de `ATEL` (avant `const ATX={`), l'ajouter dans `ATG`, puis vérifier avec un test Playwright que chaque générateur donne une réponse finie sur quelques centaines de tirages.

## Programme

Module compta (#c2410c) — Compta pour financiers
- [x] compta-1 Les trois états financiers
- [x] compta-2 Du chiffre d'affaires à l'EBITDA
- [x] compta-3 BFR et cash
- [x] compta-4 Le free cash flow
- [x] compta-5 Dette nette et bilan du financier
- [x] compta-6 Consolidation et IFRS clés pour un financier (périmètre, intérêts minoritaires, goodwill, PPA, dépréciation, IFRS 15/16 en bref)

Module valo (#0f766e) — Valorisation
- [x] valo-1 Valeur d'entreprise et valeur des titres : le bridge
- [x] valo-2 Les multiples : comparables boursiers et transactions
- [x] valo-3 Le DCF pas à pas
- [x] valo-4 Le WACC
- [x] valo-5 Valeur terminale, sensibilités et football field
- [x] valo-6 Cas particuliers : sociétés de croissance, sommes des parties, sociétés cycliques, banques et foncières (en culture générale)

Module lbo (#1d4ed8) — LBO & Private Equity
- [x] lbo-1 Qu'est-ce qu'un LBO
- [x] lbo-2 Structurer la dette d'un LBO
- [x] lbo-3 Les trois moteurs de création de valeur
- [x] lbo-4 TRI et MOIC
- [x] lbo-5 Le paper LBO
- [x] lbo-6 Management package et sortie
- [x] lbo-7 Due diligence et plan de 100 jours (thèse d'investissement, comité d'investissement, mémo d'investissement, red flags)
- [x] lbo-8 Le modèle LBO sur Excel (architecture, sources & emplois, échéancier de dette, cash sweep, circularité des intérêts, sorties et sensibilités)

Module fonds (#7c3aed) — Fonds & industrie
- [x] fonds-1 GP, LP et structure d'un fonds (société de gestion agréée AMF, FPCI, SLP, engagement, appels de fonds, durée de vie)
- [x] fonds-2 Frais de gestion, carried interest, hurdle et catch-up
- [x] fonds-3 Le waterfall européen et américain, chiffré pas à pas
- [x] fonds-4 Mesurer la performance d'un fonds (TRI net, TVPI, DPI, RVPI, courbe en J, quartiles, PME)
- [x] fonds-5 Secondaire, continuation funds, co-investissement et NAV financing
- [x] fonds-6 Le paysage du private equity en France (segments, acteurs, France Invest, fonds de place)

Module ma (#be185d) — M&A
- [x] ma-1 Le process de cession (mandat, teaser, mémo d'information, offres indicatives et fermes, data room, VDD)
- [x] ma-2 Les due diligences (financière et quality of earnings, juridique, fiscale, stratégique, ESG)
- [x] ma-3 Le SPA : prix, locked box vs completion accounts, earn-out, garantie d'actif et de passif, W&I
- [x] ma-4 Synergies, relution/dilution et financement d'une acquisition
- [x] ma-5 Les offres publiques en France (OPA, OPE, AMF, seuils, retrait obligatoire, garantie de cours)
- [x] ma-6 Contrôle des concentrations et des investissements étrangers (Commission, Autorité de la concurrence, contrôle IEF)

Module dette (#b91c1c) — Dette & financement
- [x] dette-1 Le marché du leveraged finance : banques, dette privée, syndication
- [x] dette-2 Covenants et documentation de crédit (LMA, baskets, EBITDA add-backs, cov-lite)
- [x] dette-3 High yield, notation et spreads de crédit
- [x] dette-4 Restructuring : signaux de détresse, liability management, debt-for-equity
- [x] dette-5 Les procédures collectives en France (mandat ad hoc, conciliation, sauvegarde, sauvegarde accélérée, redressement, classes de parties affectées)

Module taux (#0e7490) — Taux & marchés
- [x] taux-1 La courbe des taux, la BCE et la transmission monétaire
- [x] taux-2 Obligations : prix, rendement, duration, convexité
- [x] taux-3 Swaps, caps et couverture du risque de taux en LBO
- [x] taux-4 Marchés actions et indices : ce qu'un financier doit suivre

Module corp (#4338ca) — Corporate finance
- [x] corp-1 Structure du capital : Modigliani-Miller et théorie du compromis
- [x] corp-2 Dividendes et rachats d'actions
- [x] corp-3 IPO et augmentations de capital
- [x] corp-4 Instruments hybrides : convertibles, OCEANE, actions de préférence

Module fr (#1e3a8a) — Spécificités France
- [x] fr-1 Fiscalité d'un LBO : intégration fiscale, régime mère-fille, limitation de la déductibilité des intérêts
- [x] fr-2 Fiscalité du dirigeant cédant et du management (apport-cession, PFU, plus-values)
- [x] fr-3 Pacte d'actionnaires et droit des sociétés (SAS, gouvernance, préemption, drag/tag along, leaver)

Module secteurs (#a16207) — Analyse sectorielle
- [x] secteurs-1 Analyser un secteur et une entreprise (cinq forces, unit economics, moat)
- [x] secteurs-2 Logiciel et SaaS : ARR, rétention, rule of 40
- [x] secteurs-3 Santé, services B2B et industrie : thèses typiques du PE
- [x] secteurs-4 Infrastructures et transition énergétique

Module culture (#57534e) — Culture PE & grands deals
- [x] culture-1 Histoire du private equity, des bootstrap acquisitions aux mégafonds
- [x] culture-2 Les grands LBO et leurs leçons (succès et faillites)
- [x] culture-3 Le private equity en France depuis les années 1980
- [x] culture-4 Les grands acteurs mondiaux et français et leurs stratégies

## Synchronisation entre appareils (Supabase)

La progression (`st`) est synchronisée via un projet Supabase gratuit : compte e-mail + mot de passe, une table `progress` (script `supabase.sql`, protégée par RLS : chaque compte ne lit et n'écrit que sa ligne). Dans `index.html`, renseigner `const SB={url:"https://<projet>.supabase.co",key:"<clé anon publique>"}`. Tant que `SB` est vide, la synchronisation est masquée. À chaque ouverture et quelques secondes après chaque réponse, l'app récupère la version en ligne, la fusionne avec la locale (union, sans perte) et renvoie le résultat. « Remettre à zéro » pose `st.rz` (horodatage) : la version la plus récemment remise à zéro l'emporte.
