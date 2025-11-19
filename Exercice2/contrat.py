import json
from datetime import datetime


class Serializable:
    """Mixin pour sérialisation JSON"""

    def to_json(self):
        """Exclut l'historique car il contient des datetime non sérialisables."""
        data = {
            k: v for k, v in self.__dict__.items()
            if k != "historique"
        }
        return json.dumps(data, ensure_ascii=False)

    @classmethod
    def from_json(cls, json_str):
        data = json.loads(json_str)
        return cls(**data)


class Historisable:
    """Mixin pour gérer un historique d'états"""

    def __init__(self):
        self.historique = []

    def enregistrer_etat(self):
        """Sauvegarde une copie de l'état actuel"""
        self.historique.append((datetime.now(), self.__dict__.copy()))


class Journalisable:
    """Mixin pour journaliser une action"""

    def journaliser(self, message):
        print(f"[Journal] {datetime.now()}: {message}")


class Contrat(Serializable, Historisable, Journalisable):
    """Classe métier utilisant plusieurs mixins"""

    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description

    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification du contrat {self.id}")
        self.enregistrer_etat()
        self.description = nouvelle_desc
