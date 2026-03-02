import sqlite3

# --- CRÉATION DE LA BASE DE DONNÉES ---
conn = sqlite3.connect("calculatrice.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS historique (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    expression TEXT,
    resultat TEXT
)
""")
conn.commit()
conn.close()

# --- FONCTIONS ---
def enregistrer_calcul(expression, resultat):
    conn = sqlite3.connect("calculatrice.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO historique (expression, resultat) VALUES (?, ?)", (expression, resultat))
    conn.commit()
    conn.close()

def afficher_historique():
    conn = sqlite3.connect("calculatrice.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM historique")
    rows = cursor.fetchall()
    conn.close()
    print("\n--- Historique des calculs ---")
    for row in rows:
        print(f"{row[1]} = {row[2]}")
    print("------------------------------\n")

# --- PROGRAMME PRINCIPAL ---
print("=== Calculatrice Python avec SQLite ===")
print("Tapez une expression (ex: 2+3*4) ou 'hist' pour voir l'historique, 'quit' pour quitter.")

while True:
    expression = input(">>> ")
    
    if expression.lower() == "quit":
        print("Au revoir !")
        break
    elif expression.lower() == "hist":
        afficher_historique()
    else:
        try:
            resultat = str(eval(expression))  # ⚠ eval calcule l'expression
            print("Résultat =", resultat)
            enregistrer_calcul(expression, resultat)
        except Exception:
            print("Erreur : expression invalide")
