# app.py
import os
import pyodbc
from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret")
app.config["DB_CONN"] = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost,1433;"
    "DATABASE=GESDON;"
    "UID=sa;PWD=YourStrong!Passw0rd;"
    "TrustServerCertificate=yes;"
)

def get_conn():
    return pyodbc.connect(app.config["DB_CONN"])

@app.post("/api/register")
def register():
    data = request.get_json(force=True)
    nom = data.get("nom")
    tel = data.get("tel")
    mail = data.get("mail")
    bp = data.get("bp")
    ville = data.get("ville")
    password = data.get("password")
    if not all([nom, tel, mail, password]):
        return jsonify({"error": "champs manquants"}), 400
    hashed = generate_password_hash(password)
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Donateur (nom, tel, mail, BP, ville, password_hash) VALUES (?, ?, ?, ?, ?, ?)",
            (nom, tel, mail, bp, ville, hashed),
        )
        conn.commit()
    return jsonify({"status": "ok"}), 201

@app.post("/api/login")
def login():
    data = request.get_json(force=True)
    mail = data.get("mail")
    password = data.get("password")
    if not all([mail, password]):
        return jsonify({"error": "champs manquants"}), 400
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            "SELECT id, password_hash FROM Donateur WHERE mail = ?",
            (mail,),
        )
        row = cur.fetchone()
    if not row or not check_password_hash(row.password_hash, password):
        return jsonify({"error": "identifiants invalides"}), 401
    return jsonify({"status": "ok", "donateur_id": row.id}), 200

@app.get("/api/associations")
def list_associations():
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT idA, NomA, CompteBANK, tel, ville, pays FROM Association")
        rows = cur.fetchall()
    result = [
        {
            "idA": r.idA,
            "nom": r.NomA,
            "compte_bank": r.CompteBANK,
            "tel": r.tel,
            "ville": r.ville,
            "pays": r.pays,
        }
        for r in rows
    ]
    return jsonify(result), 200

def get_conn():
    return pyodbc.connect(app.config["DB_CONN"])

def get_conn():
    return pyodbc.connect(app.config["DB_CONN"])

@app.route("/", methods=["GET"])
def connexion():
    # Charge la liste des associations pour affichage
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT idA, NomA, CompteBANK, tel, ville, pays FROM Association")
        associations = cur.fetchall()
    return render_template("connexion.html", associations=associations)

@app.route("/register", methods=["POST"])
def register_form():
    nom = request.form.get("nom")
    tel = request.form.get("tel")
    mail = request.form.get("mail")
    bp = request.form.get("bp")
    ville = request.form.get("ville")
    password = request.form.get("password")
    if not all([nom, tel, mail, password]):
        flash("Champs manquants", "error")
        return redirect(url_for("connexion"))
    hashed = generate_password_hash(password)
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO Donateur (nom, tel, mail, BP, ville, password_hash) VALUES (?, ?, ?, ?, ?, ?)",
            (nom, tel, mail, bp, ville, hashed),
        )
        conn.commit()
    flash("Inscription réussie", "success")
    return redirect(url_for("connexion"))

@app.route("/login", methods=["POST"])
def login_form():
    mail = request.form.get("mail")
    password = request.form.get("password")
    if not all([mail, password]):
        flash("Champs manquants", "error")
        return redirect(url_for("connexion"))
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, password_hash FROM Donateur WHERE mail = ?", (mail,))
        row = cur.fetchone()
    if not row or not check_password_hash(row.password_hash, password):
        flash("Identifiants invalides", "error")
        return redirect(url_for("connexion"))
    flash(f"Connexion réussie (ID: {row.id})", "success")
    return redirect(url_for("connexion"))

if __name__ == "__main__":
    app.run(debug=True)
