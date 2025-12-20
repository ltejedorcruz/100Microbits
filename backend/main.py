from flask import Flask, jsonify, request
from db import create_tables
import microbits_controller
import mesas_controller
import asociaciones_controller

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

@app.route("/mesas", methods=["GET"])
def get_mesas():
    return jsonify(mesas_controller.get_mesas())

@app.route("/mesa", methods=["POST"])
def insert_mesa():
    body = request.get_json()
    result = mesas_controller.insert_mesa(body["numero"], body["microbit_mesa_id"])
    return jsonify(result)

@app.route("/assoc", methods=["POST"])
def asociar_cliente_a_mesa():
    body = request.get_json()

    microbit_cliente_id = body["microbit_cliente_id"]
    mesa_id = body["mesa_id"]
    rssi = body.get("rssi")
    origen = body.get("origen")

    try:
        asociaciones_controller.cerrar_asociaciones_activas(microbit_cliente_id)
        asociaciones_controller.crear_asociacion(microbit_cliente_id, mesa_id, rssi, origen)
        return jsonify(True)
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)}), 400

if __name__ == "__main__":
    create_tables()
    app.run(host="0.0.0.0", port=5001, debug=False)

