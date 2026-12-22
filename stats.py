import csv
from database import get_connection


def livres_plus_empruntes():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT l.titre, COUNT(*) AS nb
        FROM emprunt em
        JOIN exemplaire e ON em.id_exemplaire = e.id_exemplaire
        JOIN livre l ON e.isbn = l.isbn
        GROUP BY l.titre
        ORDER BY nb DESC, l.titre
        LIMIT 5
    """)
    lignes = cur.fetchall()
    cur.close()
    conn.close()
    return lignes


def adherents_en_retard():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT a.nom, a.prenom, a.email, l.titre,
               (CURRENT_DATE - em.date_retour_prevue) AS jours_retard
        FROM emprunt em
        JOIN adherent a ON em.email = a.email
        JOIN exemplaire e ON em.id_exemplaire = e.id_exemplaire
        JOIN livre l ON e.isbn = l.isbn
        WHERE em.date_retour_effective IS NULL
          AND em.date_retour_prevue < CURRENT_DATE
        ORDER BY jours_retard DESC
    """)
    lignes = cur.fetchall()
    cur.close()
    conn.close()
    return lignes


def total_penalites():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT COALESCE(SUM(montant), 0) FROM penalite")
    total = cur.fetchone()[0]
    cur.close()
    conn.close()
    return total


def afficher_tableau_de_bord():
    print("\n===== TABLEAU DE BORD =====")

    print("\n--- Livres les plus empruntes ---")
    populaires = livres_plus_empruntes()
    if not populaires:
        print("Aucun emprunt.")
    for titre, nb in populaires:
        print(f"{titre} : {nb} emprunt(s)")

    print("\n--- Adherents en retard ---")
    retards = adherents_en_retard()
    if not retards:
        print("Aucun adherent en retard.")
    for nom, prenom, email, titre, jours in retards:
        print(f"{nom} {prenom} ({email}) : '{titre}', {jours} jour(s) de retard")

    print("\n--- Total des penalites ---")
    print(f"{total_penalites()}")


def exporter_csv():
    nom_fichier = "statistiques.csv"
    with open(nom_fichier, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")

        writer.writerow(["LIVRES LES PLUS EMPRUNTES"])
        writer.writerow(["Titre", "Nombre d'emprunts"])
        for titre, nb in livres_plus_empruntes():
            writer.writerow([titre, nb])

        writer.writerow([])
        writer.writerow(["ADHERENTS EN RETARD"])
        writer.writerow(["Nom", "Prenom", "Email", "Livre", "Jours de retard"])
        for nom, prenom, email, titre, jours in adherents_en_retard():
            writer.writerow([nom, prenom, email, titre, jours])

        writer.writerow([])
        writer.writerow(["TOTAL DES PENALITES"])
        writer.writerow([total_penalites()])

    print(f"Export termine : fichier '{nom_fichier}' cree.")