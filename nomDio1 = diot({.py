cles = ("nom", "age", "ville", "filiere")
etudiant = dict.fromkeys(cles, "non renseigné")

etudiant["nom"] = input("Entrez le nom de l'étudiant : ")
etudiant["age"] = int(input("Entrez l'âge de l'étudiant : "))

print(etudiant)
# print("Nom :", etudiant["nom"])
# print("Âge :", etudiant["age"])


