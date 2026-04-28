from flask import Flask, request, render_template_string
import sqlite3
from datetime import datetime, timedelta
app = Flask(__name__)
def init_db():
    conn = sqlite3.connect("ventes.db")
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS ventes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produit TEXT,
    quantite INTEGER,
    prix REAL,
    date_vente TEXT
    )
    """)
    conn.commit()
    conn.close()

init_db()
@app.route('/')
def home():
    return '''
    <h2>Enregistrer une vente</h2>
    <form action="/save" method="post">
    Produit: <input name="produit"><br>
    Quantité: <input name="quantite"><br>
    Prix: <input name="prix"><br>
    <button type="submit">Enregistrer</button>
    </form> '''

@app.route('/save', methods=['POST'])
def save():
    produit = request.form['produit']
    quantite = int(request.form['quantite'])
    prix = float(request.form['prix'])
    conn = sqlite3.connect("ventes.db")
    cur = conn.cursor()
    cur.execute(
    "INSERT INTO ventes (produit, quantite, prix, date_vente) VALUES (?, ?, ?, ?)",
    (produit, quantite, prix, datetime.now() - timedelta(days=3) ))
    conn.commit()
    conn.close()
    return "Vente enregistrée avec succès"
app.run(host='0.0.0.0', port=5000)