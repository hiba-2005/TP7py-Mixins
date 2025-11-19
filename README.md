# TP 7 : Mixins en Python

## 1. Objectifs du TP

Ce TP a pour but de :

- Comprendre le principe des mixins en Python.
- Structurer des comportements transversaux (journalisation, historique, sérialisation, validation).
- Favoriser la réutilisation de code par composition plutôt que par héritage hiérarchique.
- Mettre en pratique la séparation des responsabilités dans des classes métiers simples.

Les exercices portent sur des classes métiers comme `Document`, `Contrat` et `Tache`, enrichies par plusieurs mixins.

---



## . Exercice 1 : Document et mixins de base

### Objectif

Modéliser une classe `Document` en utilisant des mixins pour :

- horodatage d’actions,
- validation,
- historique et/ou sérialisation (selon extensions).

### Mixins utilisés (exemple)

- `Horodatable` : méthode `horodatage()`.
- `Validable` : méthode `valider()` (et éventuellement des méthodes internes de validation).
- `Serializable` (en extension) : méthode `to_json()`.
- `Historisable` (en extension) : gestion d’un historique interne.

### Classe métier

- `Document` : possède au minimum `titre` et `contenu`.
- Méthode principale : `sauvegarder()` qui :
  - horodate l’action,
  - valide le document,
  - affiche un message de confirmation,
  - éventuellement enregistre une trace dans l’historique.


### Résultat visuel
<div align="center"> <img src="image/Exercice1.jpg" alt="Résultat Exercice 1" width="1000"/> <p><em>Figure 1</em></p> </div>

##  Exercice 2 : Contrat, sérialisation, historique et journalisation

### Objectif

Modéliser une classe `Contrat` combinant plusieurs mixins :

- sérialisation JSON,
- historique d’états,
- journalisation des actions.

### Mixins utilisés

- `Serializable` :
  - `to_json()` : convertit l’objet en chaîne JSON.
  - `from_json()` : recrée un objet à partir d’une chaîne JSON.
- `Historisable` :
  - attribut `historique` (liste) pour stocker les snapshots d’états.
  - `enregistrer_etat()` pour garder l’ancienne version de l’objet.
- `Journalisable` :
  - `journaliser(message)` pour afficher une trace datée.

### Classe métier

- `Contrat` :
  - attributs : `id`, `description`.
  - composition via `class Contrat(Serializable, Historisable, Journalisable):`
  - méthode `modifier(nouvelle_desc)` :
    - journalise l’action,
    - enregistre l’état précédent dans `historique`,
    - met à jour la description.


### Résultat visuel
<div align="center"> <img src="image/Exercice2.jpg" alt="Résultat Exercice 2" width="1000"/> <p><em>Figure 2</em></p> </div>
---

##  Exercice 3 : Tâche, validation, historique des descriptions, journalisation

### Objectif

Mettre en place un système de gestion de tâches professionnelles avec :

- titre obligatoire et validé automatiquement,
- historique des anciennes descriptions,
- journalisation de toutes les actions importantes.

### Mixins à créer

1. `ValidationMixin`  
   - Rôle : validation métier simple.
   - Méthode typique : `valider_titre()` qui vérifie que `titre` est :
     - présent,
     - de type `str`,
     - non vide.

2. `HistoriqueMixin`  
   - Rôle : conserver les anciennes versions de la description.
   - Attribut : par exemple `_historique_descriptions` (liste).
   - Méthodes :
     - `enregistrer_version(ancienne_description)`
     - `afficher_historique()`

3. `JournalisationMixin`  
   - Rôle : afficher une trace dans la console.
   - Méthode :
     - `journaliser(message)` utilisant `datetime.datetime.now()`.

### Classe métier : `Tache`

- Attributs minimum :
  - `titre`
  - `description`
  - `date_creation`
- Composition :
  - `class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):`
- Méthodes :
  - `__init__(titre, description)` :
    - initialise les attributs,
    - enregistre la date de création,
    - valide le titre,
    - journalise la création.
  - `mettre_a_jour(description)` :
    - valide le titre,
    - enregistre l’ancienne description dans l’historique,
    - met à jour la description,
    - journalise l’opération.
  - `afficher_historique()` :
    - affiche les anciennes versions de la description.

### Résultat visuel
<div align="center"> <img src="image/Exercice3.jpg" alt="Résultat Exercice 3" width="1000"/> <p><em>Figure 3</em></p> </div>

---

## Contraintes et bonnes pratiques

- Préférer la composition par mixins à un héritage profond et rigide.
- Utiliser `datetime.datetime.now()` pour horodatage et journalisation.
- Utiliser le module `copy` si besoin pour figer des états (ex : anciennes descriptions).
- Séparer clairement :
  - le code métier (définitions de classes),
  - le code de test ou de démonstration (scripts `test_*.py`).
- Respecter la responsabilité de chaque mixin :
  - un mixin = un rôle bien précis.

---

## 7. Organisation globale possible du TP

Exemple de structure de projet :

```text
TP7_Mixins/
│
├── document.py
├── test.py
│
├── contrat.py
├── test.py
│
├── tache.py
├── test.py
│
├── image
└── README.md
