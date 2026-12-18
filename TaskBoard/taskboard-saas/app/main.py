from flask import Flask, jsonify, request
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Penyimpanan in-memory agar demo sederhana (aplikasi stateless, Faktor VI).
tasks = []
_next_id = 1


@app.get("/")
def index():
    return jsonify(app=app.config["APP_NAME"], env=app.config["APP_ENV"], status="ok")


@app.get("/health")
def health():
    # Dipakai health check Target Group pada ALB.
    return jsonify(status="healthy"), 200


@app.get("/tasks")
def list_tasks():
    return jsonify(tasks)


@app.post("/tasks")
def create_task():
    global _next_id
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    if not title:
        return jsonify(error="title wajib diisi"), 400
    task = {"id": _next_id, "title": title, "done": False}
    _next_id += 1
    tasks.append(task)
    return jsonify(task), 201


@app.patch("/tasks/<int:task_id>")
def toggle_task(task_id):
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = not t["done"]
            return jsonify(t)
    return jsonify(error="task tidak ditemukan"), 404


@app.delete("/tasks/<int:task_id>")
def delete_task(task_id):
    global tasks
    before = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    if len(tasks) == before:
        return jsonify(error="task tidak ditemukan"), 404
    return "", 204
