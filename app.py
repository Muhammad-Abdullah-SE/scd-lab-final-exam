from typing import Any, Dict, List
from flask import Flask, jsonify, request
from fee import RATE_MAP, calculate_fee

app = Flask(__name__)

DEMO_API_KEY: str = "secret-demo-key-2026"
quotes: List[Dict[str, Any]] = []


def _is_authorized() -> bool:
    api_key = request.headers.get("X-API-Key")
    return api_key == DEMO_API_KEY


@app.route("/quotes", methods=["POST"])
def create_quote():
    if not _is_authorized():
        return jsonify({"error": "Unauthorized: missing or invalid X-API-Key"}), 401

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Invalid JSON payload."}), 400

    kind = payload.get("kind")
    quantity = payload.get("quantity")

    if not isinstance(kind, str) or kind not in RATE_MAP:
        return jsonify({
            "error": f"Invalid or missing 'kind'. Allowed: {', '.join(RATE_MAP.keys())}."
        }), 400

    if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 1:
        return jsonify({"error": "Invalid or missing 'quantity'. Must be a positive integer."}), 400

    fee = calculate_fee(kind, quantity)
    quote = {
        "id": len(quotes) + 1,
        "kind": kind,
        "quantity": quantity,
        "unit_rate": RATE_MAP[kind],
        "total_fee": fee,
    }
    quotes.append(quote)
    return jsonify(quote), 201


@app.route("/quotes", methods=["GET"])
def get_quotes():
    return jsonify({"count": len(quotes), "quotes": quotes}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
