# Carry — culture finance

Web app installable (PWA). Tout tient dans `index.html`. Le contenu hebdomadaire est dans `weekly.json`, chargé au démarrage.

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
