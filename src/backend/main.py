from flask import Flask, jsonify, request
from db import load_db
import clientes_controller
import mesas_controller
import asociaciones_controller

app = Flask(__name__)

# --- ENDPOINTS necesarios -> para ApiManager ---


# CLIENTES:

@app.route("/clientes", methods=["GET"])
def get_clientes():
    # ApiManager necesita -> [[id, nombre, activo], ...]
    # microbits_controller.get_microbits_names() -> [id, nombre, activo] de todos en lista
    return jsonify(clientes_controller.get_clients_names())

@app.route("/cliente", methods=["POST"])
def insert_client():
    body = request.get_json()
    return jsonify(clientes_controller.insert_client(body["name"]))

@app.route("/cliente/del/<int:id>", methods=["GET"])
def delete_client(id):
    return jsonify(clientes_controller.delete_by_id(id))

@app.route("/cliente/<int:id>", methods=["GET"])
def get_cliente(id):
    return jsonify(clientes_controller.get_by_id(id))

@app.route("/cliente/on", methods=["GET"])
def client_on():
    """Busca un cliente libre, lo activa y devuelve sus datos"""
    client = clientes_controller.get_available_client()
    if client:
        c_id, c_name = client
        clientes_controller.set_activo_status(c_id, True)
        return jsonify({"id": c_id, "name": c_name})
    return jsonify({"error": "No available clients"}), 404

@app.route("/cliente/off/<int:c_id>", methods=["GET"])
def client_off(c_id):
    """Desactiva un cliente"""
    clientes_controller.set_activo_status(c_id, False)
    # Al apagarlo --> desasociar_cliente
    if asociaciones_controller.val_asociacion_activa(c_id):
        asociaciones_controller.desasociar_cliente(c_id)
    return jsonify(True)


# MESAS:

@app.route("/mesas", methods=["GET"])
def get_mesas():
    # ApiManager necesita -> [[id, nombre_mesa], ...]
    # mesas_controller.get_mesas_names() -> [id, nombre_mesa] de todos en lista
    return jsonify(mesas_controller.get_mesas_names())

@app.route("/mesa", methods=["POST"])
def insert_mesa():
    body = request.get_json()
    return jsonify(mesas_controller.insert_mesa(body["name"]))

@app.route("/mesa/del/<int:id>", methods=["GET"])
def delete_mesa(id):
    return jsonify(mesas_controller.delete_by_id(id))

@app.route("/mesa/<int:id>", methods=["GET"])
def get_mesa(id):
    return jsonify(mesas_controller.get_by_id(id))


# --- NUEVOS ENDPOINTS necesarios -> para ApiManager ---

@app.route("/assocs", methods=["GET"])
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
    
def load_data():
    """Cargar datos de la DB a memoria de la API. 
    Preserva asociaciones existentes para continuidad ante reinicios."""
    mesas_existentes = mesas_controller.get_mesas_names()
    clientes_existentes = clientes_controller.get_clients_names()
    
    nombres_mesas_requeridas = ["A", "B", "C", "D", "E"]
    nombres_clientes_requeridos = ["CA", "CB", "CC", "CD", "CE", "CF", "CG"]
    
    # Obtener nombres existentes
    mesas_nombres = [m[1] for m in mesas_existentes]
    clientes_nombres = [c[1] for c in clientes_existentes]
    
    # Agregar mesas faltantes
    mesas_faltantes = [m for m in nombres_mesas_requeridas if m not in mesas_nombres]
    if mesas_faltantes:
        for nombre in mesas_faltantes:
            mesas_controller.insert_mesa(nombre)
        print(f"✓ {len(mesas_faltantes)} tables microbits added: {', '.join(mesas_faltantes)}")
    
    # Agregar clientes faltantes
    clientes_faltantes = [c for c in nombres_clientes_requeridos if c not in clientes_nombres]
    if clientes_faltantes:
        for nombre in clientes_faltantes:
            clientes_controller.insert_client(nombre)
        print(f"✓ {len(clientes_faltantes)} client microbits added: {', '.join(clientes_faltantes)}")
    
    # Cargar asociaciones existentes:
    asociaciones_actuales = asociaciones_controller.get_asociaciones()
    if asociaciones_actuales:
        print(f"✓ Loaded existing associations from database:")
        for mesa_id, clientes_ids in asociaciones_actuales:
            print(f"  - Table {mesa_id}: {len(clientes_ids)} client(s)")
    else:
        print("✓ No existing associations found in database.")
    
    print("✓ Database initialized - ready to serve.")
    

if __name__ == "__main__":
    load_db()
    load_data()
    app.run(host="0.0.0.0", port=5001, debug=False)
    