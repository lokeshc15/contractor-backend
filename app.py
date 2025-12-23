from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ---------------- HOME ----------------
@app.route("/")
def home():
    return "Backend is running 🚀"


# ---------------- LOGIN ----------------
@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({"msg": "No data received"}), 400

    email = data.get("email")
    password = data.get("password")

    # TEMP hardcoded login (hackathon safe)
    if email == "agent@test.com" and password == "1234":
        return jsonify({
            "msg": "Login success",
            "role": "agent",
            "id": 1
        }), 200

    if email == "contractor@test.com" and password == "1234":
        return jsonify({
            "msg": "Login success",
            "role": "contractor",
            "id": 2
        }), 200

    return jsonify({"msg": "Invalid credentials"}), 401


# ---------------- JOB DATA (TEMP) ----------------
jobs = [
    {
        "id": 1,
        "title": "Electrician Work",
        "description": "Office wiring maintenance",
        "status": "OPEN"
    },
    {
        "id": 2,
        "title": "Plumbing Job",
        "description": "Apartment water leakage fix",
        "status": "OPEN"
    }
]


# ---------------- GET JOBS ----------------
@app.route("/api/jobs", methods=["GET"])
def get_jobs():
    return jsonify(jobs), 200


# ---------------- CREATE JOB (AGENT) ----------------
@app.route("/api/create-job", methods=["POST"])
def create_job():
    data = request.get_json()

    if not data:
        return jsonify({"msg": "No data received"}), 400

    title = data.get("title")
    description = data.get("description")

    if not title or not description:
        return jsonify({"msg": "Invalid data"}), 400

    new_job = {
        "id": len(jobs) + 1,
        "title": title,
        "description": description,
        "status": "OPEN"
    }

    jobs.append(new_job)

    return jsonify({
        "msg": "Job created successfully",
        "job": new_job
    }), 201


# ---------------- APPLY JOB (CONTRACTOR) ----------------
@app.route("/api/apply/<int:job_id>", methods=["POST"])
def apply_job(job_id):
    for job in jobs:
        if job["id"] == job_id:
            job["status"] = "APPLIED"
            return jsonify({"msg": "Applied successfully"}), 200

    return jsonify({"msg": "Job not found"}), 404


# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
