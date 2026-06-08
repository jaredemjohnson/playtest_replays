from datetime import datetime, timezone
import json
from pathlib import Path

from flask import Flask, jsonify, request

app = Flask(__name__)

DATA_FILE = Path("playtest_data.jsonl")


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.post("/playtest-send-data")
def receive_playtest_data():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify(error="Request body must be a JSON object"), 400

    if not data.get("player_id"):
        return jsonify(error="Missing required field: player_id"), 400

    record = {
        "received_at": datetime.now(timezone.utc).isoformat(),
        "ip_address": request.remote_addr,
        "data": data,
    }

    with DATA_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")

    return jsonify(status="saved"), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
