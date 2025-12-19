import os
import razorpay
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from orchestrator.planner import plan_trip_end_to_end
from services.emailer import send_itinerary_email
# Load environment variables
load_dotenv(os.path.join(os.path.dirname(__file__), ".env.sample"))
# Initialize Razorpay client
razorpay_client = razorpay.Client(
    auth=(os.getenv("RAZORPAY_KEY_ID"), os.getenv("RAZORPAY_KEY_SECRET"))
)
def create_app():
    app = Flask(__name__)
    app.secret_key = os.getenv("SECRET_KEY", "dev")
    # --- Home route ---
    @app.get("/")
    def home():
        return render_template(
            "index.html",
            RAZORPAY_KEY_ID=os.getenv("RAZORPAY_KEY_ID")
        )
    # --- Trip Planner API ---
    @app.post("/api/plan")
    def api_plan():
        payload = request.get_json() or {}
        user_prompt = payload.get("prompt", "").strip()
        email = payload.get("email", "").strip()

        if not user_prompt:
            return jsonify({"ok": False, "error": "Prompt is required"}), 400

        try:
            result = plan_trip_end_to_end(user_prompt, user_email=email)
            # Ensure numeric total_price
            total_price = result.get("total_price", 0)
            result["total_price"] = float(total_price)

            if email:
                send_itinerary_email(email, result.get("itinerary_html", ""), subject="Your Trip Itinerary")

            return jsonify({"ok": True, "result": result})
        except Exception as e:
            return jsonify({"ok": False, "error": str(e)}), 500

    # --- Create Razorpay order ---
    @app.post("/api/create-order")
    def create_order_api():
        payload = request.get_json() or {}
        amount = payload.get("amount")  # amount in INR

        try:
            amount = float(amount)
        except:
            return jsonify({"ok": False, "error": "Invalid amount"}), 400

        if amount <= 0:
            return jsonify({"ok": False, "error": "Amount must be greater than 0"}), 400

        try:
            order = razorpay_client.order.create(
                {
                    "amount": int(amount * 100),  # paise
                    "currency": "INR",
                    "payment_capture": 1
                }
            )
            return jsonify({"ok": True, "order": order})
        except Exception as e:
            return jsonify({"ok": False, "error": str(e)}), 500

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)