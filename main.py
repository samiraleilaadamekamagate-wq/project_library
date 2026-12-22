from livres import (lister_livres, rechercher_livre, ajouter_livre,
                    ajouter_exemplaire, creer_auteur)
from adherents import lister_adherents, ajouter_adherent
from emprunts import enregistrer_emprunt, enregistrer_retour, reserver_livre
from stats import afficher_tableau_de_bord, exporter_csv


def afficher_menu():
    print("\n===== BIBLIOTHEQUE =====")
    print("1. Voir la liste des livres")
    print("2. Voir la liste des adherents")
    print("3. Rechercher un livre")
    print("4. Ajouter un adherent")
    print("5. Ajouter un livre")
    print("6. Ajouter un exemplaire")
    print("7. Enregistrer un emprunt")
    print("8. Enregistrer un retour")
    print("9. Ajouter un auteur")
    print("10. Reserver un livre")
    print("11. Tableau de bord")
    print("12. Exporter les statistiques en CSV")
    print("0. Quitter")


def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            lister_livres()
        elif choix == "2":
            lister_adherents()
        elif choix == "3":
            terme = input("Titre, auteur ou categorie : ")
            rechercher_livre(terme)
        elif choix == "4":
            ajouter_adherent()
        elif choix == "5":
            ajouter_livre()
        elif choix == "6":
            ajouter_exemplaire()
        elif choix == "7":
            enregistrer_emprunt()
        elif choix == "8":
            enregistrer_retour()
        elif choix == "9":
            creer_auteur()
        elif choix == "10":
            reserver_livre()
        elif choix == "11":
            afficher_tableau_de_bord()
        elif choix == "12":
            exporter_csv()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, reessayez.")


if __name__ == "__main__":
    main()