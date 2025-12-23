from flask import Blueprint, request, jsonify
from db import get_db

auth = Blueprint("auth", __name__)

@auth.route("/register", methods=["POST"])
def register():
    data = request.json
    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO users (name,email,password,role) VALUES (%s,%s,%s,%s)",
        (data["name"], data["email"], data["password"], data["role"])
    )
    db.commit()
    return jsonify({"msg": "Registered successfully"})

@auth.route("/login", methods=["POST"])
def login():
    data = request.json
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM users WHERE email=%s AND password=%s",
                (data["email"], data["password"]))
    user = cur.fetchone()
    if user:
        return jsonify({"msg": "Login success", "role": user["role"], "id": user["id"]})
    return jsonify({"msg": "Invalid login"}), 401
