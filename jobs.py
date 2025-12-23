from flask import Blueprint, request, jsonify
from db import get_db

jobs = Blueprint("jobs", __name__)

@jobs.route("/create_job", methods=["POST"])
def create_job():
    data = request.json
    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO jobs (title,description,status,agent_id) VALUES (%s,%s,'OPEN',%s)",
        (data["title"], data["description"], data["agent_id"])
    )
    db.commit()
    return jsonify({"msg": "Job created"})

@jobs.route("/jobs", methods=["GET"])
def view_jobs():
    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM jobs WHERE status='OPEN'")
    return jsonify(cur.fetchall())
