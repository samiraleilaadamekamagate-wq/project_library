from database import get_connection


def lister_livres():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT isbn, titre, annee_publication FROM livre ORDER BY titre")
    livres = cur.fetchall()
    cur.close()
    conn.close()

    print("\n--- LISTE DES LIVRES ---")
    for isbn, titre, annee in livres:
        print(f"{isbn} | {titre} | {annee}")


def rechercher_livre(terme):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT DISTINCT l.isbn, l.titre
        FROM livre l
        LEFT JOIN livre_auteur la ON l.isbn = la.isbn
        LEFT JOIN auteur a ON la.id_auteur = a.id_auteur
        LEFT JOIN categorie c ON l.id_categorie = c.id_categorie
        WHERE l.titre ILIKE %s OR a.nom ILIKE %s OR c.nom ILIKE %s
    """, (f"%{terme}%", f"%{terme}%", f"%{terme}%"))
    resultats = cur.fetchall()
    cur.close()
    conn.close()

    print(f"\n--- RESULTATS POUR '{terme}' ---")
    if not resultats:
        print("Aucun livre trouve.")
        return
    for isbn, titre in resultats:
        print(isbn, "|", titre)


def afficher_choix(requete, titre):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(requete)
    lignes = cur.fetchall()
    cur.close()
    conn.close()

    print(f"\n{titre}")
    for ligne in lignes:
        print("  ", " | ".join(str(x) for x in ligne))


def creer_auteur():
    """Cree un auteur et retourne son numero (None si echec)."""
    nom = input("Nom de l'auteur : ")
    prenom = input("Prenom de l'auteur : ")
    nationalite = input("Nationalite : ")

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO auteur (nom, prenom, nationalite) "
            "VALUES (%s, %s, %s) RETURNING id_auteur",
            (nom, prenom, nationalite)
        )
        id_auteur = cur.fetchone()[0]
        conn.commit()
        print(f"Auteur ajoute avec succes ! ")
        return id_auteur
    except Exception as e:
        conn.rollback()
        print("Erreur : l'auteur n'a pas ete ajoute.")
        print(e)
        return None
    finally:
        cur.close()
        conn.close()


def ajouter_livre():
    isbn = input("ISBN : ")
    titre = input("Titre : ")
    annee = input("Annee de publication : ")
    resume = input("Resume : ")

    afficher_choix("SELECT id_categorie, nom FROM categorie ORDER BY id_categorie", "Categories :")
    id_categorie = input("Numero de la categorie : ")

    afficher_choix("SELECT id_editeur, nom FROM editeur ORDER BY id_editeur", "Editeurs :")
    id_editeur = input("Numero de l'editeur : ")

    reponse = input("\nL'auteur existe deja dans la base ? (o/n) : ").lower()
    if reponse == "n":
        print("Creation du nouvel auteur :")
        id_auteur = creer_auteur()
        if id_auteur is None:
            print("Livre non ajoute (auteur non cree).")
            return
    else:
        afficher_choix("SELECT id_auteur, prenom, nom FROM auteur ORDER BY id_auteur", "Auteurs :")
        id_auteur = input("Numero de l'auteur : ")

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO livre (isbn, titre, annee_publication, resume, id_categorie, id_editeur) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (isbn, titre, annee, resume, id_categorie, id_editeur)
        )
        cur.execute(
            "INSERT INTO livre_auteur (isbn, id_auteur) VALUES (%s, %s)",
            (isbn, id_auteur)
        )
        conn.commit()
        print("Livre ajoute avec succes !")
    except Exception as e:
        conn.rollback()
        print("Erreur : le livre n'a pas ete ajoute.")
        print(e)
    finally:
        cur.close()
        conn.close()


def ajouter_exemplaire():
    lister_livres()
    isbn = input("\nISBN du livre : ")
    code_barres = input("Code-barres (ex : BAR011) : ")
    print("Etat : neuf, bon ou abime")
    etat = input("Etat de l'exemplaire : ").lower()

    if etat not in ("neuf", "bon", "abime"):
        print("Etat invalide. Utilisez : neuf, bon ou abime.")
        return

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO exemplaire (code_barres, etat, isbn) VALUES (%s, %s, %s)",
            (code_barres, etat, isbn)
        )
        conn.commit()
        print("Exemplaire ajoute avec succes !")
    except Exception as e:
        conn.rollback()
        print("Erreur : l'exemplaire n'a pas ete ajoute.")
        print(e)
    finally:
        cur.close()
        conn.close()