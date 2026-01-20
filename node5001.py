from flask import Flask, request, jsonify

app = Flask(__name__)

# storage lokal node (in memory)
store = {}

@app.route("/set", methods=["PUT"])
def set_value():
    data = request.json
    key = data.get("key")
    value = data.get("value")

    store[key] = value
    return jsonify({"status": "ok", "stored": {key: value}})

@app.route("/get", methods=["GET"])
def get_value():
    key = request.args.get("key")

    if key in store:
        return jsonify({"status": "ok", "key": key, "value": store[key]})
    else:
        return jsonify({"status": "not_found", "key": key})

@app.route("/debug", methods=["GET"])
def debug():
    return jsonify(store)

@app.route("/internal_set", methods=["POST"])
def internal_set():
    data = request.json
    key = data.get("key")
    value = data.get("value")

    store[key] = value
    return jsonify({"status": "replica_ok", "stored": {key: value}})

if __name__ == "__main__":
    app.run(port=5001)