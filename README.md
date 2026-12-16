# validation-z2mc

Projet de validation formelle en Python (*From Zero to Model Checking*).

## Structure du projet

- `z2mc/graphs/` : abstractions de graphes enracinés (`RootedGraph`) et implémentations extensionnelles.
- `z2mc/traversal/` : algorithmes de parcours et de recherche (BFS).
- `z2mc/examples/` : modèles et cas d'étude (NBits, Tours de Hanoï, etc.).
- `tests/` : suite de tests unitaires (`unittest`).

## Lancer les tests

```bash
python3 -m unittest discover -s tests -v
```
