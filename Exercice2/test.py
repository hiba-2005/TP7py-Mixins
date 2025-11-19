from contrat import Contrat

c = Contrat(1, "Initial")
c.modifier("Révisé")
print(c.to_json())