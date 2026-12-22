from flask import Flask, Response, render_template, request, jsonify
import pickle
import numpy as np

from affordability import estimate_monthly_mortgage
from api_catalog import get_api_endpoints
from comparison import summarize_price_comparison
from currency import get_supported_currencies
from error_helpers import build_error_payload, is_api_request
from export_utils import predictions_to_csv
from feature_importance import extract_feature_importance
from history import PredictionHistory
from logging_config import get_logger
from metrics import RequestMetrics
from presets import get_preset_by_id, get_presets
from pricing import compute_price, format_price_text
from validation import ValidationError, get_feature_schema, parse_house_features

app = Flask(__name__)
logger = get_logger()
metrics = RequestMetrics()
history = PredictionHistory()

# Load the trained model
with open("house_price_model.pkl", "rb") as f:
    model = pickle.load(f)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model_loaded": model is not None})


@app.route("/api/metrics", methods=["GET"])
def api_metrics():
    return jsonify(metrics.snapshot())


@app.route("/api/history", methods=["GET"])
def api_history():
    return jsonify({"history": history.recent()})


@app.route("/api/endpoints", methods=["GET"])
def api_endpoints():
    return jsonify({"endpoints": get_api_endpoints()})


@app.route("/api/currencies", methods=["GET"])
def api_currencies():
    return jsonify({"currencies": get_supported_currencies()})


@app.route("/api/model-info", methods=["GET"])
def api_model_info():
    return jsonify({
        "model_type": type(model).__name__,
        "features": get_feature_schema(),
    })


@app.route("/api/model-importance", methods=["GET"])
def api_model_importance():
    feature_names = [item["name"] for item in get_feature_schema()]
    coefs = getattr(model, "coef_", [])
    return jsonify({
        "importance": extract_feature_importance(coefs, feature_names)
    })


@app.route("/api/presets", methods=["GET"])
def api_presets():
    return jsonify({"presets": get_presets()})


@app.route("/api/presets/<preset_id>", methods=["GET"])
def api_preset_detail(preset_id: str):
    preset = get_preset_by_id(preset_id)
    if preset is None:
        return jsonify(build_error_payload("Preset not found.", 404)), 404
    return jsonify(preset)


@app.route("/predict", methods=["POST"])
def predict():
    try:
        features = [parse_house_features(request.form)]
    except ValidationError as exc:
        return render_template("index.html", prediction_text=f"Invalid input: {exc}"), 400

    prediction = model.predict(features)
    price = compute_price(prediction[0])

    return render_template(
        "index.html",
        prediction_text=format_price_text(price)
    )


@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json(force=True, silent=True)
    try:
        features = [parse_house_features(data)]
    except ValidationError as exc:
        return jsonify({"error": str(exc)}), 400

    prediction = model.predict(features)
    price = compute_price(prediction[0])
    logger.info("API prediction generated: price=%.2f", price)
    return jsonify({
        "price": price,
        "prediction_text": format_price_text(price)
    })


@app.route("/api/predict/batch", methods=["POST"])
def api_predict_batch():
    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("items"), list):
        return jsonify({"error": "Request body must be a JSON object with an 'items' list."}), 400

    items = data["items"]
    if not items:
        return jsonify({"error": "'items' list must not be empty."}), 400

    parsed_rows = []
    for idx, item in enumerate(items):
        try:
            parsed_rows.append(parse_house_features(item))
        except ValidationError as exc:
            return jsonify({"error": f"Item {idx}: {exc}"}), 400

    predictions = model.predict(parsed_rows)
    results = []
    for pred in predictions:
        price = compute_price(pred)
        results.append({
            "price": price,
            "prediction_text": format_price_text(price)
        })

    return jsonify({"predictions": results})


@app.route("/api/export/csv", methods=["POST"])
def api_export_csv():
    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("items"), list) or not data["items"]:
        return jsonify({"error": "Request body must include a non-empty 'items' list."}), 400

    parsed_rows = []
    for idx, item in enumerate(data["items"]):
        try:
            parsed_rows.append(parse_house_features(item))
        except ValidationError as exc:
            return jsonify({"error": f"Item {idx}: {exc}"}), 400

    prices = [compute_price(pred) for pred in model.predict(parsed_rows)]
    csv_text = predictions_to_csv(data["items"], prices)
    return Response(
        csv_text,
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=predictions.csv"},
    )


@app.route("/api/compare", methods=["POST"])
def api_compare():
    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("items"), list) or not data["items"]:
        return jsonify({"error": "Request body must include a non-empty 'items' list."}), 400

    parsed_rows = []
    for idx, item in enumerate(data["items"]):
        try:
            parsed_rows.append(parse_house_features(item))
        except ValidationError as exc:
            return jsonify({"error": f"Item {idx}: {exc}"}), 400

    prices = [compute_price(pred) for pred in model.predict(parsed_rows)]
    summary = summarize_price_comparison(prices)
    summary["prices"] = prices
    return jsonify(summary)


@app.route("/api/affordability", methods=["POST"])
def api_affordability():
    data = request.get_json(force=True, silent=True)
    if not isinstance(data, dict) or "price" not in data:
        return jsonify({"error": "Request body must include 'price'."}), 400
    try:
        result = estimate_monthly_mortgage(
            price=float(data["price"]),
            down_payment_pct=float(data.get("down_payment_pct", 0.20)),
            annual_rate=float(data.get("annual_rate", 0.065)),
            years=int(data.get("years", 30)),
        )
    except (TypeError, ValueError) as exc:
        return jsonify({"error": str(exc)}), 400
    return jsonify(result)


@app.errorhandler(404)
def handle_not_found(error):
    if is_api_request(request.path):
        return jsonify(build_error_payload("Endpoint not found.", 404)), 404
    return render_template("index.html", prediction_text="Page not found."), 404


@app.errorhandler(405)
def handle_method_not_allowed(error):
    if is_api_request(request.path):
        return jsonify(build_error_payload("Method not allowed.", 405)), 405
    return render_template("index.html", prediction_text="Method not allowed."), 405


if __name__ == "__main__":
    app.run(debug=True)