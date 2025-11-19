from flask import Flask, request, jsonify
from tasks import send_email_task, log_time_sync

app = Flask(__name__)
@app.route("/")
def home():
    return {"status": "running", "message": "Messaging system is active"}


@app.route("/action")
def action():
    if "sendmail" in request.args:
        email = request.args.get("sendmail")
        task = send_email_task.delay(email)
        return {"status": "queued", "email": email, "task_id": task.id}

    if "talktome" in request.args:
        timestamp = log_time_sync()
        return {"status": "logged", "timestamp": timestamp}

    return {"error": "Use ?sendmail=email or ?talktome"}, 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

