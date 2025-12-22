from flask import Flask, jsonify, request
from db import create_tables, migrate_schema
import microbits_controller
import mesas_controller
import asociaciones_controller
import pedidos_controller
import notificaciones_controller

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

@app.route("/microbit/<mb_id>/heartbeat", methods=["POST"])
def heartbeat(mb_id):
    # marca last_seen_ts = now
    result = mesas_controller.marcar_last_seen_microbit(mb_id)
    return jsonify(result)

@app.route("/mesas/estado", methods=["GET"])
def estado_mesas():
    # timeout por query param: /mesas/estado?timeout=10
    timeout = request.args.get("timeout", default=10, type=int)
    return jsonify(mesas_controller.get_estado_mesas(timeout))

@app.route("/pedidos", methods=["GET"])
def get_pedidos():
    return jsonify(pedidos_controller.get_pedidos())

@app.route("/pedido", methods=["POST"])
def crear_pedido():
    body = request.get_json()
    estado = body.get("estado", "CREADO")
    result = pedidos_controller.crear_pedido(estado, body["microbit_cliente_id"])
    return jsonify(result)

@app.route("/pedido/<pedido_id>/estado", methods=["POST"])
def set_estado_pedido(pedido_id):
    body = request.get_json()
    result = pedidos_controller.set_estado_pedido(pedido_id, body["estado"])
    return jsonify(result)

@app.route("/pedido/<pedido_id>/delivered", methods=["POST"])
def cerrar_pedido(pedido_id):
    result = pedidos_controller.cerrar_pedido(pedido_id)
    return jsonify(result)

@app.route("/notify", methods=["POST"])
def notify_ready():
    body = request.get_json()
    result = notificaciones_controller.crear_notificacion(body["pedido_id"], body["microbit_cliente_id"], "ALERT_READY")
    return jsonify(result)

@app.route("/notify/<notif_id>/ack", methods=["POST"])
def notify_ack(notif_id):
    result = notificaciones_controller.ack_notificacion(notif_id)
    return jsonify(result)

@app.route("/notificaciones", methods=["GET"])
def get_notificaciones():
    return jsonify(notificaciones_controller.get_notificaciones())

if __name__ == "__main__":
    create_tables()
    migrate_schema()
    app.run(host="0.0.0.0", port=5001, debug=False)

