import os
import razorpay

def create_order(amount_inr: int, receipt_id: str = "trip_booking"):
    """
    Create a Razorpay order for the trip payment.
    amount_inr → INR (Razorpay needs paise, so x100).
    """
    try:
        # Load credentials fresh each time to ensure they're available
        RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID")
        RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET")
        
        if not RAZORPAY_KEY_ID or not RAZORPAY_KEY_SECRET:
            raise RuntimeError("Razorpay credentials not found in environment variables")
        
        client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))
        
        order = client.order.create({
            "amount": int(amount_inr * 100),   # INR to paise
            "currency": "INR",
            "payment_capture": 1,         # Auto capture after payment
            "receipt": receipt_id
        })
        return order
    except Exception as e:
        raise RuntimeError(f"Razorpay order creation failed: {str(e)}")
