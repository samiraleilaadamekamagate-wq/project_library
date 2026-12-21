from database import get_connection


def lister_adherents():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT numero_adherent, nom, prenom, email, telephone
        FROM adherent
        ORDER BY nom
    """)
    adherents = cur.fetchall()
    cur.close()
    conn.close()

    print("\n--- LISTE DES ADHERENTS ---")
    for numero, nom, prenom, email, tel in adherents:
        print(f"{numero} | {nom} {prenom} | {email} | {tel}")


def ajouter_adherent():
    nom = input("Nom : ")
    prenom = input("Prenom : ")
    email = input("Email : ")
    telephone = input("Telephone : ")
    print("Abonnement : 1 = Etudiant, 2 = Standard, 3 = Premium")
    id_abonnement = input("Votre choix : ")

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO adherent (nom, prenom, email, telephone, id_abonnement) "
            "VALUES (%s, %s, %s, %s, %s)",
            (nom, prenom, email, telephone, id_abonnement)
        )
        conn.commit()
        print("Adherent ajoute avec succes !")
    except Exception as e:
        conn.rollback()
        print("Erreur : l'adherent n'a pas ete ajoute.")
        print(e)
    finally:
        cur.close()
        conn.close()