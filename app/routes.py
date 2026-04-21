from flask import request, jsonify, Blueprint, render_template
from .ml_engine import predict_surplus, le_type
from .models import RescueRequest, db
from .data_store import RESTAURANTS
from .driver import find_nearby_ngos

main = Blueprint('main', __name__)

# -------------------------------
# GET VALID RESTAURANT TYPES
# -------------------------------
@main.route("/api/restaurant-types", methods=["GET"])
def get_restaurant_types():
    """Returns the valid restaurant types from the ML encoder"""
    try:
        types = list(le_type.classes_)
        return jsonify({"restaurant_types": types})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# -------------------------------
# HOME ROUTE
# -------------------------------
@main.route("/")
def home():
    return render_template("index.html")


# -------------------------------
# PREDICT + CREATE REQUEST
# -------------------------------
@main.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        if not data:
            return jsonify({"error": "No data provided"}), 400

        # ✅ Step 1: Predict surplus
        predicted = predict_surplus(data)

        # ✅ Step 2: Get restaurant location
        restaurant_id = data.get("restaurant_id")

        if not restaurant_id or restaurant_id not in RESTAURANTS:
            return jsonify({"error": "Invalid or missing restaurant_id"}), 400

        location = RESTAURANTS[restaurant_id]
        r_lat = location["lat"]
        r_lon = location["lon"]

        # ✅ Step 3: Get food type
        food_type = data.get("food_type")

        if not food_type:
            return jsonify({"error": "food_type is required (veg / non-veg)"}), 400

        # ✅ Step 4: Find nearby NGOs
        nearby_ngos = find_nearby_ngos(
            r_lat,
            r_lon,
            food_type,
            predicted,
            max_distance=50
        )

        if not nearby_ngos:
            return jsonify({"error": "No NGO found within 50km", "debug": {
                "restaurant_lat": r_lat,
                "restaurant_lon": r_lon,
                "food_type": food_type,
                "predicted_surplus": predicted
            }}), 400

        # ✅ Step 5: Create request (NO NGO assigned yet)
        req = RescueRequest(
            restaurant=restaurant_id,
            quantity=predicted,
            status="PENDING_NGO"
        )

        db.session.add(req)
        db.session.commit()

        # Debug (optional)
        print("Nearby NGOs:", nearby_ngos)

        # ✅ Step 6: Return response
        return jsonify({
            "predicted_surplus": predicted,
            "nearby_ngos": nearby_ngos,
            "rescue_id": req.id
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# -------------------------------
# GET NGO REQUESTS
# -------------------------------
@main.route("/ngo/requests", methods=["POST"])
def get_ngo_requests():
    data = request.json

    if not data:
        return jsonify({"error": "No data provided"}), 400

    ngo_name = data.get("ngo_name")

    requests = RescueRequest.query.filter_by(status="PENDING_NGO").all()

    return jsonify([
        {
            "id": r.id,
            "restaurant": r.restaurant,
            "quantity": r.quantity,
            "status": r.status
        }
        for r in requests
    ])


# -------------------------------
# NGO ACCEPT / REJECT
# -------------------------------
@main.route("/ngo/respond", methods=["POST"])
def ngo_respond():
    data = request.json

    if not data:
        return jsonify({"error": "No data provided"}), 400

    req = RescueRequest.query.get(data.get("rescue_id"))

    if not req:
        return jsonify({"error": "Invalid request"}), 404

    # 🔥 Prevent multiple NGOs accepting
    if req.status != "PENDING_NGO":
        return jsonify({"error": "Already taken"}), 400

    if data.get("action") == "ACCEPT":
        req.status = "NGO_CONFIRMED"
        req.ngo = data.get("ngo_name")
    else:
        req.status = "CANCELLED"

    db.session.commit()

    return jsonify({"message": "Response recorded"})


# -------------------------------
# DEBUG ROUTE (OPTIONAL)
# -------------------------------
@main.route("/all", methods=["GET"])
def all_requests():
    reqs = RescueRequest.query.all()

    return jsonify([
        {
            "id": r.id,
            "restaurant": r.restaurant,
            "quantity": r.quantity,
            "status": r.status,
            "ngo": getattr(r, "ngo", None)
        }
        for r in reqs
    ])