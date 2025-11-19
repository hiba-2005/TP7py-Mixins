from datetime import datetime
import copy


class ValidationMixin:
    """Vérifie que la tâche a toujours un titre valide."""

    def valider_titre(self):
        if not getattr(self, "titre", None):
            raise ValueError("Le titre est obligatoire.")
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit être une chaîne non vide.")


class HistoriqueMixin:
    """Enregistre les anciennes versions de la description."""

    def __init__(self):
        self._historique_descriptions = []

    def enregistrer_version(self, ancienne_description):
      
        self._historique_descriptions.append(
            (datetime.now(), copy.copy(ancienne_description))
        )

    def afficher_historique(self):
        if not self._historique_descriptions:
            print("Aucun historique disponible.")
            return
        print("Historique des descriptions :")
        for date_modif, desc in self._historique_descriptions:
            print(f"- {date_modif} | {desc}")


class JournalisationMixin:
    """Affiche dans la console une trace des actions."""

    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    """Classe représentant une tâche professionnelle."""

    def __init__(self, titre, description):
        HistoriqueMixin.__init__(self) 
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()

        self.valider_titre()
        self.journaliser(f"Tâche créée : '{self.titre}'")

    def mettre_a_jour(self, nouvelle_description):
        """Met à jour la description en gardant l'historique et en journalisant."""
        self.valider_titre() 
      
        self.enregistrer_version(self.description)
       
        self.description = nouvelle_description
       
        self.journaliser(f"Description mise à jour pour la tâche '{self.titre}'")
