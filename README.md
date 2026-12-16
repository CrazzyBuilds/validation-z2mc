# validation-z2mc

Projet de validation formelle en Python (*From Zero to Model Checking*).

## Structure du projet

- `z2mc/graphs/` : interface `RootedGraph`, implémentations extensionnelles et décorateurs (`ParentTracer`).
- `z2mc/traversal/` : algorithmes de parcours et de recherche (`breadth_first_search`, `breadth_first_traversal`, `bfs_search`).
- `z2mc/examples/` : modèles et cas d'étude (`Person`, `NBits`, `Hanoi`).
- `tests/` : suite de tests unitaires (`unittest`).
- `docs/decisions.md` : journal des choix d'architecture et clarifications client.

## Lancer les tests

```bash
python3 -m unittest discover -s tests -v
```

## Exécuter les exemples

```bash
python3 -m z2mc.examples.hanoi 3
python3 -m z2mc.examples.nbits 10 5
```
