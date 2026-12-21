from datetime import date, timedelta
from database import get_connection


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
        # 1. L'adherent existe ? Quel est son abonnement ?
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

        # 2. REGLE 1 : limite d'emprunts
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

        # 3. REGLE 2 : exemplaire deja emprunte
        cur.execute(
            "SELECT 1 FROM emprunt "
            "WHERE id_exemplaire = %s AND date_retour_effective IS NULL",
            (id_exemplaire,)
        )
        if cur.fetchone() is not None:
            print("Refuse : cet exemplaire est deja emprunte.")
            return

        # 4. Tout est bon : on enregistre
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