from flask import Blueprint, request, jsonify
from db import get_db

apply = Blueprint("apply", __name__)

@apply.route("/apply_job", methods=["POST"])
def apply_job():
    data = request.json
    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO applications (job_id,contractor_id,status) VALUES (%s,%s,'APPLIED')",
        (data["job_id"], data["contractor_id"])
    )
    db.commit()
    return jsonify({"msg": "Applied successfully"})

@apply.route("/approve", methods=["POST"])
def approve():
    data = request.json
    db = get_db()
    cur = db.cursor()
    cur.execute("UPDATE applications SET status='APPROVED' WHERE id=%s",
                (data["application_id"],))
    cur.execute("UPDATE jobs SET status='APPROVED' WHERE id=%s",
                (data["job_id"],))
    db.commit()
    return jsonify({"msg": "Approved"})
