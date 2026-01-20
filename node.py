import requests
import datetime

from flask import Flask, request, jsonify
from ring import HashRing

app = Flask(__name__)

# storage lokal node (in memory)
store = {}

nodes = ["127.0.0.1:5000", "127.0.0.1:5001", "127.0.0.1:5002"]
ring = HashRing(nodes)

def log_event(message):
    with open("cluster_log.txt", "a") as f:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        f.write(f"[{time}] {message}\n")

@app.route("/set", methods=["PUT"])
def set_value():
    data = request.json
    key = data.get("key")
    value = data.get("value")

    # Replicate key to owner and successor nodes
    target_nodes = ring.get_nodes_for_key(key, replica_count=3)

    results = []

    for node in target_nodes:
        try:
            requests.post(f"http://{node}/internal_set",
                          json={"key": key, "value": value}, timeout=1)

            log_event(f"SET key '{key}' replicated to {node}")

            results.append(f"{node} OK")
        except:
            log_event(f"FAILED replicate key '{key}' to {node}")
            results.append(f"{node} FAIL")

    return jsonify({
        "key": key,
        "replicated_nodes": target_nodes,
        "results": results
    })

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

@app.route("/get_distributed", methods=["GET"])
def get_distributed():
    key = request.args.get("key")
    owner = ring.get_node(key)

    # coba ambil dari owner
    try:
        log_event(f"GET key '{key}' try owner {owner}")
        r = requests.get(f"http://{owner}/get", params={"key": key}, timeout=1)
        return jsonify({"source": owner, "data": r.json()})
    except:
        log_event(f"GET key '{key}' owner {owner} FAILED, fallback to replicas")

    # fallback ke replica lain
    replicas = ring.get_nodes_for_key(key, replica_count=3)
    replicas.remove(owner)

    for replica in replicas:
        try:
            r = requests.get(f"http://{replica}/get", params={"key": key}, timeout=1)
            if r.json().get("status") == "ok":
                log_event(f"GET key '{key}' fallback success from {replica}")
                return jsonify({"source": replica, "data": r.json()})
        except:
            continue

    log_event(f"GET key '{key}' NOT FOUND in cluster")
    return jsonify({"status": "not_found_cluster"})

if __name__ == "__main__":
    app.run(port=5000)