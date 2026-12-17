import os

# chemin_fichier =input("Saisir le chemin du fichier :")

# if os.path.exists(chemin_fichier):
#     if os.path.isfile(chemin_fichier):
#         print("le fichier existe ")
#     elif os.path.isdir(chemin_fichier):
#         print("le chemin est un répertoire ")
        
# else:
#     print("le fichier n'existe pas.")

#====================================================

# os.getcwd()

# chemin_autre_dossier = input("Saisir le chemin d'un autre dossier :")

# if os.path.exists(chemin_autre_dossier):
#     print("le chemin existe ")
#     os.chdir(chemin_autre_dossier)
# else:
#     print("le chemin n'existe pas ")

# print("le chemin actuel est : ", os.getcwd())
# print("les fichiers et dossiers dans le répertoire courant sont :")
# print(os.listdir(chemin_autre_dossier))

#====================================================

# os.mkdir("Entreprise")
# os.chdir("Entreprise")

# os.getcwd()
# os.mkdir("Documents")
# os.mkdir("Employes")
# os.mkdir("Archives")

# os.getcwd("Entreprise/Documents")
# open("rapport.txt", "a").close()
# os.listdir("Entreprise")

#====================================================

os.getcwd("Entreprise")
open("notes.txt", "a").close()
texte = input("Saisir le texte à ajouter dans le fichier :")

with open("notes.txt", "a") as f:
    f.write(texte)

print(f, "le texte a été ajouté dans le fichier notes.txt")










