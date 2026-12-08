import os
import requests
from flask import Flask, jsonify, request, send_from_directory
from chaintrust_core import validate_request, parse_explorer_payload

app = Flask(__name__)
API_KEY = os.environ.get("ETHERSCAN_API_KEY", "").strip()
API_URL = "https://api.etherscan.io/v2/api"

@app.get("/")
def home():
    return send_from_directory("static", "index.html")

@app.get("/api/health")
def health():
    return jsonify(status="ok", service="ChainTrust", version="0.4")

@app.post("/api/contract")
def contract():
    body = request.get_json(silent=True) or {}
    chain, address = str(body.get("chain", "")), str(body.get("address", "")).strip()
    valid, error = validate_request(chain, address)
    if not valid:
        return jsonify(error=error), 400
    if not API_KEY:
        return jsonify(error="Explorer API key is not configured on this server."), 503
    try:
        response = requests.get(API_URL, params={
            "chainid": chain, "module": "contract", "action": "getsourcecode",
            "address": address, "apikey": API_KEY
        }, timeout=(4, 15))
        response.raise_for_status()
        payload = response.json()
    except requests.Timeout:
        return jsonify(error="Explorer request timed out."), 504
    except requests.RequestException:
        return jsonify(error="Could not reach explorer service."), 502
    except ValueError:
        return jsonify(error="Explorer returned invalid JSON."), 502
    result = parse_explorer_payload(payload, chain, address)
    return jsonify(result), 200 if result.get("ok") else 422

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
