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



# --- ENDPOINTS EXISTENTES ajustados -> para ApiManager ---

@app.route("/clientes", methods=["GET"])
def get_microbits():
    # ApiManager necesita -> [[id, nombre, activo], ...]
    # microbits_controller.get_microbits_names() -> [id, nombre, activo] de todos en lista
    return jsonify(microbits_controller.get_microbits_names())

@app.route("/mesas", methods=["GET"])
def get_mesas():
    # ApiManager necesita -> [[id, nombre_mesa], ...]
    # mesas_controller.get_mesas_names() -> [id, nombre_mesa] de todos en lista
    return jsonify(mesas_controller.get_mesas_names())

# --- NUEVOS ENDPOINTS necesarios -> para ApiManager ---

@app.route("/clientes/on", methods=["GET"])
def client_on():
    """Busca un cliente libre, lo activa y devuelve sus datos"""
    client = microbits_controller.get_available_client()
    if client:
        c_id, c_name = client
        microbits_controller.set_activo_status(c_id, True)
        return jsonify({"id": c_id, "name": c_name})
    return jsonify({"error": "No available clients"}), 404

@app.route("/clientes/off/<int:c_id>", methods=["GET"])
def client_off(c_id):
    """Desactiva un cliente"""
    microbits_controller.set_activo_status(c_id, False)
    # Al apagarlo --> desasociar_cliente
    if asociaciones_controller.val_asociacion_activa(c_id):
        asociaciones_controller.desasociar_cliente(c_id)
    return jsonify(True)

@app.route("/asociaciones", methods=["GET"])
def get_mesas_clientes():
    """Devuelve la ocupación actual de las mesas"""
    return jsonify(asociaciones_controller.get_asociaciones())

@app.route("/assoc", methods=["POST"])
def asociar_cliente_a_mesa():
    """Asocia un cliente a una mesa"""
    body = request.get_json()
    # ApiManager envía "cliente_id" y "mesa_id" en json
    c_id = body["cliente_id"]
    m_id = body["mesa_id"]
    try:
        if asociaciones_controller.val_asociacion_activa(c_id):
            asociaciones_controller.desasociar_cliente(c_id)
        asociaciones_controller.crear_asociacion(c_id, m_id)
        return jsonify(True)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route("/deassoc", methods=["POST"])
def desasociar():
    """Desasocia un cliente de una mesa -> True (False si no existía asociación)"""
    body = request.get_json()
    c_id = body["cliente_id"]
    try:
        if asociaciones_controller.val_asociacion_activa(c_id):
            asociaciones_controller.desasociar_cliente(c_id)
            return jsonify(True)
        return jsonify(False)
    except Exception as e:
        return jsonify({"error": str(e)}), 400
    