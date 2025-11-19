from tache import Tache

t = Tache("Préparer le rapport", "Rédiger la première version du rapport mensuel.")

t.mettre_a_jour("Ajouter la section sur les ventes du dernier trimestre.")

t.mettre_a_jour("Finaliser le rapport et l'envoyer au manager.")

print("\nDescription actuelle :")
print(t.description)

print()
t.afficher_historique()
