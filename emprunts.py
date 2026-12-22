from datetime import date, timedelta
from database import get_connection

TARIF_PAR_JOUR = 100  # penalite par jour de retard


def lister_exemplaires():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT e.id_exemplaire, l.titre, e.code_barres,
               EXISTS (SELECT 1 FROM emprunt em
                       WHERE em.id_exemplaire = e.id_exemplaire
                         AND em.date_retour_effective IS NULL)
        FROM exemplaire e
        JOIN livre l ON e.isbn = l.isbn
        ORDER BY e.id_exemplaire
    """)
    lignes = cur.fetchall()
    cur.close()
    conn.close()

    print("\n--- EXEMPLAIRES ---")
    for id_ex, titre, code, emprunte in lignes:
        statut = "EMPRUNTE" if emprunte else "disponible"
        print(f"{id_ex} | {titre} | {code} | {statut}")


def enregistrer_emprunt():
    lister_exemplaires()
    email = input("\nEmail de l'adherent : ")
    id_exemplaire = input("Numero de l'exemplaire : ")
    matricule = input("Matricule du bibliothecaire (ex : BIB001) : ")

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            SELECT ab.max_emprunts, ab.duree_max_pret
            FROM adherent a
            JOIN abonnement ab ON a.id_abonnement = ab.id_abonnement
            WHERE a.email = %s
        """, (email,))
        ligne = cur.fetchone()
        if ligne is None:
            print("Refuse : adherent introuvable.")
            return
        max_emprunts, duree = ligne

        cur.execute(
            "SELECT COUNT(*) FROM emprunt "
            "WHERE email = %s AND date_retour_effective IS NULL",
            (email,)
        )
        en_cours = cur.fetchone()[0]
        if en_cours >= max_emprunts:
            print(f"Refuse : cet adherent a deja {en_cours} emprunt(s) en cours "
                  f"(maximum : {max_emprunts}).")
            return

        cur.execute(
            "SELECT 1 FROM emprunt "
            "WHERE id_exemplaire = %s AND date_retour_effective IS NULL",
            (id_exemplaire,)
        )
        if cur.fetchone() is not None:
            print("Refuse : cet exemplaire est deja emprunte.")
            return

        aujourdhui = date.today()
        retour_prevu = aujourdhui + timedelta(days=duree)
        cur.execute(
            "INSERT INTO emprunt (date_emprunt, date_retour_prevue, "
            "id_exemplaire, matricule, email) VALUES (%s, %s, %s, %s, %s)",
            (aujourdhui, retour_prevu, id_exemplaire, matricule, email)
        )
        conn.commit()
        print(f"Emprunt enregistre ! Retour prevu le {retour_prevu}.")
    except Exception as e:
        conn.rollback()
        print("Erreur : l'emprunt n'a pas ete enregistre.")
        print(e)
    finally:
        cur.close()
        conn.close()


def lister_emprunts_en_cours():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT em.id_emprunt, l.titre, em.email, em.date_retour_prevue
        FROM emprunt em
        JOIN exemplaire e ON em.id_exemplaire = e.id_exemplaire
        JOIN livre l ON e.isbn = l.isbn
        WHERE em.date_retour_effective IS NULL
        ORDER BY em.id_emprunt
    """)
    lignes = cur.fetchall()
    cur.close()
    conn.close()

    print("\n--- EMPRUNTS EN COURS ---")
    if not lignes:
        print("Aucun emprunt en cours.")
    for id_emp, titre, email, prevu in lignes:
        print(f"{id_emp} | {titre} | {email} | retour prevu le {prevu}")


def enregistrer_retour():
    lister_emprunts_en_cours()
    id_emprunt = input("\nNumero de l'emprunt a rendre : ")

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "SELECT date_retour_prevue, date_retour_effective "
            "FROM emprunt WHERE id_emprunt = %s",
            (id_emprunt,)
        )
        ligne = cur.fetchone()
        if ligne is None:
            print("Refuse : emprunt introuvable.")
            return
        retour_prevu, retour_effectif = ligne
        if retour_effectif is not None:
            print("Refuse : cet emprunt a deja ete rendu.")
            return

        aujourdhui = date.today()
        cur.execute(
            "UPDATE emprunt SET date_retour_effective = %s WHERE id_emprunt = %s",
            (aujourdhui, id_emprunt)
        )

        if aujourdhui > retour_prevu:
            jours_retard = (aujourdhui - retour_prevu).days
            montant = jours_retard * TARIF_PAR_JOUR
            cur.execute(
                "INSERT INTO penalite (montant, payee, id_emprunt) "
                "VALUES (%s, %s, %s)",
                (montant, False, id_emprunt)
            )
            print(f"Retour enregistre avec {jours_retard} jour(s) de retard.")
            print(f"Penalite : {jours_retard} x {TARIF_PAR_JOUR} = {montant}")
        else:
            print("Retour enregistre. Aucun retard, pas de penalite.")

        conn.commit()
    except Exception as e:
        conn.rollback()
        print("Erreur : le retour n'a pas ete enregistre.")
        print(e)
    finally:
        cur.close()
        conn.close()





def reserver_livre():
    lister_exemplaires()
    email = input("\nEmail de l'adherent : ")
    isbn = input("ISBN du livre a reserver : ")

    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT 1 FROM adherent WHERE email = %s", (email,))
        if cur.fetchone() is None:
            print("Refuse : adherent introuvable.")
            return

        cur.execute("SELECT titre FROM livre WHERE isbn = %s", (isbn,))
        ligne = cur.fetchone()
        if ligne is None:
            print("Refuse : livre introuvable.")
            return
        titre = ligne[0]

        cur.execute("""
            SELECT COUNT(*) FROM exemplaire e
            WHERE e.isbn = %s
              AND NOT EXISTS (SELECT 1 FROM emprunt em
                              WHERE em.id_exemplaire = e.id_exemplaire
                                AND em.date_retour_effective IS NULL)
        """, (isbn,))
        if cur.fetchone()[0] > 0:
            print(f"Refuse : '{titre}' est disponible, vous pouvez l'emprunter.")
            return

        cur.execute(
            "SELECT 1 FROM reservation "
            "WHERE email = %s AND isbn = %s AND statut = 'en attente'",
            (email, isbn)
        )
        if cur.fetchone() is not None:
            print("Refuse : cet adherent a deja reserve ce livre.")
            return

        cur.execute(
            "INSERT INTO reservation (date_reservation, statut, isbn, email) "
            "VALUES (%s, %s, %s, %s)",
            (date.today(), "en attente", isbn, email)
        )
        conn.commit()
        print(f"Reservation enregistree pour '{titre}' (en attente).")
    except Exception as e:
        conn.rollback()
        print("Erreur : la reservation n'a pas ete enregistree.")
        print(e)
    finally:
        cur.close()
        conn.close()