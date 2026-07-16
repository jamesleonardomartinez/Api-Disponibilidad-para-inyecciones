from flask import Flask, request, jsonify

app = Flask(__name__)

users = []
next_id = 1


@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users)


@app.route("/users", methods=["POST"])
def create_user():
    global next_id

    data = request.get_json(force=True, silent=True)
    if not data or not isinstance(data, dict):
        data = request.form.to_dict()
    if not data:
        data = request.args.to_dict()
    if not data:
        return jsonify({"error": "Envia datos en JSON, form o query params"}), 400

    allowed_fields = {"nombre", "edad", "email", "ciudad"}
    filtered = {k: data[k] for k in allowed_fields if k in data}

    if not filtered:
        return jsonify({"error": "Debes enviar al menos uno de estos campos: nombre, edad, email, ciudad"}), 400

    user = {"id": next_id, **filtered}
    next_id += 1
    users.append(user)
    return jsonify(user), 201


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        return jsonify({"error": "Usuario no encontrado"}), 404
    return jsonify(user)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
