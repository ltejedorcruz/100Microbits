from flask import Flask, jsonify, request
from db import create_tables
import microbits_controller

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"ok": True})

@app.route("/microbits", methods=["GET"])
def get_microbits():
    microbits = microbits_controller.get_microbits()
    return jsonify(microbits)

@app.route("/microbit/<mb_id>", methods=["GET"])
def get_microbit_by_id(mb_id):
    microbit = microbits_controller.get_by_id(mb_id)
    return jsonify(microbit)

@app.route("/microbit", methods=["POST"])
def insert_microbit():
    body = request.get_json()
    result = microbits_controller.insert_microbit(body["hw_uid"], body["tipo"])
    return jsonify(result)

@app.route("/microbit/<mb_id>", methods=["DELETE"])
def delete_microbit(mb_id):
    result = microbits_controller.delete_microbit(mb_id)
    return jsonify(result)

if __name__ == "__main__":
    create_tables()
    app.run(host="0.0.0.0", port=5001, debug=False)

