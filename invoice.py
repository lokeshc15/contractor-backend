from flask import Blueprint, request, jsonify
from db import get_db

invoice = Blueprint("invoice", __name__)

@invoice.route("/upload_invoice", methods=["POST"])
def upload_invoice():
    data = request.json
    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO invoices (job_id,amount) VALUES (%s,%s)",
        (data["job_id"], data["amount"])
    )
    db.commit()
    return jsonify({"msg": "Invoice uploaded"})
