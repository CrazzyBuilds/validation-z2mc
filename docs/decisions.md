# Décisions d'architecture et choix de conception

Ce document consigne les choix d'architecture et les clarifications validées avec l'enseignant (« client ») au fil des séances.

## TD1 — Graphes enracinés et parcours (BFS)

| Sujet | Choix retenu | Justification / Origine |
| --- | --- | --- |
| Cas limites des graphes explicites (`{}`, `[]`, `None`) | Validation **fail-fast** dans les constructeurs (`TypeError` pour un mauvais type ou `None`, `ValueError` pour un graphe ou une liste de racines vide). | Choix laissé libre par l'enseignant à condition d'être explicite. Évite de masquer des erreurs de construction en renvoyant silencieusement un ensemble vide. |
| Moteur BFS générique & DRY | Un seul algorithme cœur `breadth_first_search(graph, on_entry, opaque)` ; `breadth_first_traversal` et `bfs_search` sont de simples wrappers au-dessus. | Évite toute duplication de la boucle BFS et suit directement le pseudocode générique du cours. |
| Arrêt anticipé du BFS (`on_entry`) | `on_entry(vertex, opaque)` est évalué **avant** l'insertion de `vertex` dans `known` (`K`). | Conforme au pseudocode du cours : en cas d'arrêt immédiat (`terminate=True`), le sommet déclencheur n'est pas inclus dans `K` retourné. |
| Découplage de `ParentTracer` | Placé dans `z2mc/graphs/decorators.py` plutôt que dans un exemple spécifique (`Hanoi`). | C'est un décorateur générique de `RootedGraph`, réutilisable sur n'importe quel graphe (notamment les futurs systèmes de transitions). |
| Interface `ABC` + `Protocol` (*duck typing*) | Nos graphes héritent de `RootedGraph(ABC)` (`@abstractmethod`), tandis que les algorithmes et décorateurs valident les entrées via `RootedGraphProtocol` (`@runtime_checkable Protocol`). | Combine sécurité à l'instanciation de nos classes et ouverture au *duck typing* Python, tout en conservant un `TypeError` clair en cas de mauvais argument. |
