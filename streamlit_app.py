# import os
# import streamlit as st
# import razorpay
# from dotenv import load_dotenv
# from orchestrator.planner import plan_trip_end_to_end
# from services.emailer import send_itinerary_email

# # -----------------------------
# # ENV & Razorpay Setup
# # -----------------------------
# load_dotenv(os.path.join(os.path.dirname(__file__), ".env.sample"))

# razorpay_client = razorpay.Client(
#     auth=(os.getenv("RAZORPAY_KEY_ID"), os.getenv("RAZORPAY_KEY_SECRET"))
# )

# # -----------------------------
# # STREAMLIT PAGE CONFIG
# # -----------------------------
# st.set_page_config(page_title="AI Travel Planner 🌍", page_icon="🌴", layout="wide")

# st.title("🌍 AI Travel Planner (Streamlit Edition)")
# st.caption("Your intelligent travel companion — plan, book, and explore ✈️")

# # -----------------------------
# # INPUTS
# # -----------------------------
# st.subheader("🧭 Plan Your Trip")

# prompt = st.text_area(
#     "Enter your travel request:",
#     placeholder="e.g., Plan me a 5-day trip to Bali focusing on beaches and adventure",
#     height=100,
# )
# email = st.text_input("Email (optional, to receive itinerary):", placeholder="you@example.com")

# # -----------------------------
# # PLAN GENERATION
# # -----------------------------
# if st.button("✨ Generate Travel Plan"):
#     if not prompt.strip():
#         st.warning("Please enter a valid travel prompt.")
#     else:
#         with st.spinner("Generating your AI-powered itinerary..."):
#             try:
#                 result = plan_trip_end_to_end(prompt, user_email=email)
#                 total_price = float(result.get("total_price", 0.0))

#                 st.success("✅ Trip plan generated successfully!")

#                 # Display plan summary
#                 st.subheader("📋 Trip Summary")
#                 st.write(result.get("summary", "No summary available."))

#                 # Display itinerary HTML (if present)
#                 if "itinerary_html" in result:
#                     st.subheader("🗺️ Itinerary Preview")
#                     st.components.v1.html(result["itinerary_html"], height=500, scrolling=True)

#                 # Show estimated total price
#                 st.subheader("💰 Estimated Total Cost")
#                 st.metric(label="Total Price (INR)", value=f"{total_price:,.2f}")

#                 # Send itinerary email
#                 if email:
#                     send_itinerary_email(email, result.get("itinerary_html", ""), subject="Your Trip Itinerary")
#                     st.info(f"📧 Itinerary sent to {email}")

#                 # Razorpay Payment Section
#                 st.subheader("💳 Proceed to Payment")
#                 st.write("This demo uses Razorpay test mode.")

#                 if st.button("Create Razorpay Order"):
#                     with st.spinner("Creating Razorpay order..."):
#                         order = razorpay_client.order.create(
#                             {
#                                 "amount": int(total_price * 100),
#                                 "currency": "INR",
#                                 "payment_capture": 1,
#                             }
#                         )
#                         st.success("✅ Order created successfully!")
#                         st.json(order)

#             except Exception as e:
#                 st.error(f"❌ Error generating trip plan: {e}")

# # -----------------------------
# # FOOTER
# # -----------------------------
# st.markdown("---")
# st.caption("Built with ❤️ by Kabir Malhotra | Powered by Streamlit")
######################################################################################################################################


# import os
# import streamlit as st
# import razorpay
# from dotenv import load_dotenv
# from orchestrator.planner import plan_trip_end_to_end
# from services.emailer import send_itinerary_email

# # -----------------------------
# # ENV & Razorpay Setup
# # -----------------------------
# load_dotenv(os.path.join(os.path.dirname(__file__), ".env.sample"))

# RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID")
# RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET")

# razorpay_client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))

# # -----------------------------
# # STREAMLIT PAGE CONFIG
# # -----------------------------
# st.set_page_config(page_title="AI Travel Planner 🌍", page_icon="🌴", layout="wide")

# st.title("🌍 AI Travel Planner (Streamlit Edition)")
# st.caption("Your intelligent travel companion — plan, book, and explore ✈️")

# # -----------------------------
# # INPUTS
# # -----------------------------
# st.subheader("🧭 Plan Your Trip")

# prompt = st.text_area(
#     "Enter your travel request:",
#     placeholder="e.g., Plan me a 5-day trip to Bali focusing on beaches and adventure",
#     height=100,
# )
# email = st.text_input("Email (optional, to receive itinerary):", placeholder="you@example.com")

# # -----------------------------
# # PLAN GENERATION
# # -----------------------------
# if st.button("✨ Generate Travel Plan"):
#     if not prompt.strip():
#         st.warning("Please enter a valid travel prompt.")
#     else:
#         with st.spinner("Generating your AI-powered itinerary..."):
#             try:
#                 result = plan_trip_end_to_end(prompt, user_email=email)
#                 total_price = float(result.get("total_price", 0.0))

#                 st.success("✅ Trip plan generated successfully!")

#                 # Display plan summary
#                 st.subheader("📋 Trip Summary")
#                 st.write(result.get("summary", "No summary available."))

#                 # Display itinerary HTML (if present)
#                 if "itinerary_html" in result:
#                     st.subheader("🗺️ Itinerary Preview")
#                     st.components.v1.html(result["itinerary_html"], height=500, scrolling=True)

#                 # Show estimated total price
#                 st.subheader("💰 Estimated Total Cost")
#                 st.metric(label="Total Price (INR)", value=f"{total_price:,.2f}")

#                 # Send itinerary email
#                 if email:
#                     send_itinerary_email(email, result.get("itinerary_html", ""), subject="Your Trip Itinerary")
#                     st.info(f"📧 Itinerary sent to {email}")

#                 # Razorpay Payment Section
#                 st.subheader("💳 Proceed to Payment")
#                 st.write("This demo uses Razorpay Test Mode.")

#                 if st.button("Create Razorpay Order"):
#                     with st.spinner("Creating Razorpay order..."):
#                         try:
#                             order = razorpay_client.order.create(
#                                 {
#                                     "amount": int(total_price * 100),
#                                     "currency": "INR",
#                                     "payment_capture": 1,
#                                 }
#                             )
#                             st.success("✅ Order created successfully!")
#                             st.json(order)

#                             # -----------------------------
#                             # RAZORPAY CHECKOUT FORM
#                             # -----------------------------
#                             order_id = order["id"]
#                             checkout_html = f"""
#                             <form>
#                               <script src="https://checkout.razorpay.com/v1/checkout.js"
#                                 data-key="{RAZORPAY_KEY_ID}"
#                                 data-amount="{int(total_price * 100)}"
#                                 data-currency="INR"
#                                 data-order_id="{order_id}"
#                                 data-buttontext="Pay Now"
#                                 data-name="AI Travel Planner"
#                                 data-description="Trip Booking Payment"
#                                 data-theme.color="#3399cc">
#                               </script>
#                             </form>
#                             """
#                             st.components.v1.html(checkout_html, height=700)
#                         except Exception as e:
#                             st.error(f"⚠️ Razorpay order creation failed: {e}")

#             except Exception as e:
#                 st.error(f"❌ Error generating trip plan: {e}")

# # -----------------------------
# # FOOTER
# # -----------------------------
# st.markdown("---")
# st.caption("Built with ❤️ by Kabir Malhotra | Powered by Streamlit")
###################################################################################################################33333


import os
import streamlit as st
import razorpay
import json
from dotenv import load_dotenv
from orchestrator.planner import plan_trip_end_to_end
from services.emailer import send_itinerary_email

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI Travel Planner 🌍", 
    page_icon="✈️", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
        font-family: 'Inter', sans-serif;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main container */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }
    
    /* Header styling */
    .main-header {
        text-align: center;
        padding: 3rem 0 2rem 0;
        margin-bottom: 2rem;
    }
    
    .main-title {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #22d3ee 0%, #06b6d4 50%, #0891b2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        text-shadow: 0 0 30px rgba(34, 211, 238, 0.3);
    }
    
    .main-subtitle {
        font-size: 1.2rem;
        color: #94a3b8;
        font-weight: 400;
        margin-bottom: 2rem;
    }
    
    /* Card styles */
    .glass-card {
        background: rgba(30, 41, 59, 0.7);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(34, 211, 238, 0.2);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    .price-card {
        background: linear-gradient(135deg, rgba(34, 211, 238, 0.1) 0%, rgba(6, 182, 212, 0.1) 100%);
        border: 2px solid #22d3ee;
        border-radius: 24px;
        padding: 2.5rem;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 0 0 50px rgba(34, 211, 238, 0.2);
        position: relative;
        overflow: hidden;
    }
    
    .price-card::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg, transparent, rgba(34, 211, 238, 0.1), transparent);
        animation: shimmer 3s infinite;
    }
    
    @keyframes shimmer {
        0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
    }
    
    .price-amount {
        font-size: 3rem;
        font-weight: 700;
        color: #22c55e;
        margin: 1rem 0;
        text-shadow: 0 0 20px rgba(34, 197, 94, 0.3);
        position: relative;
        z-index: 1;
    }
    
    /* Button styles */
    .stButton > button {
        background: linear-gradient(135deg, #06b6d4 0%, #22d3ee 100%);
        color: #0f172a;
        border: none;
        border-radius: 16px;
        font-weight: 600;
        padding: 0.75rem 2rem;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(34, 211, 238, 0.3);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(34, 211, 238, 0.4);
    }
    
    /* Input styles */
    .stTextArea > div > div > textarea {
        background: rgba(30, 41, 59, 0.8);
        border: 2px solid rgba(34, 211, 238, 0.3);
        border-radius: 16px;
        color: #e2e8f0;
        font-size: 1rem;
        padding: 1rem;
    }
    
    .stTextArea > div > div > textarea:focus {
        border-color: #22d3ee;
        box-shadow: 0 0 20px rgba(34, 211, 238, 0.3);
    }
    
    .stTextInput > div > div > input {
        background: rgba(30, 41, 59, 0.8);
        border: 2px solid rgba(34, 211, 238, 0.3);
        border-radius: 12px;
        color: #e2e8f0;
        padding: 0.75rem;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #22d3ee;
        box-shadow: 0 0 15px rgba(34, 211, 238, 0.3);
    }
    
    /* Sidebar styles */
    .css-1d391kg {
        background: rgba(15, 23, 42, 0.95);
        backdrop-filter: blur(10px);
    }
    
    /* Expander styles */
    .streamlit-expanderHeader {
        background: rgba(30, 41, 59, 0.6);
        border-radius: 12px;
        border: 1px solid rgba(34, 211, 238, 0.2);
    }
    
    /* Success/Error message styles */
    .stSuccess {
        background: rgba(34, 197, 94, 0.1);
        border: 1px solid rgba(34, 197, 94, 0.3);
        border-radius: 12px;
    }
    
    .stError {
        background: rgba(239, 68, 68, 0.1);
        border: 1px solid rgba(239, 68, 68, 0.3);
        border-radius: 12px;
    }
    
    .stInfo {
        background: rgba(34, 211, 238, 0.1);
        border: 1px solid rgba(34, 211, 238, 0.3);
        border-radius: 12px;
    }
    
    /* Sample button styles */
    .sample-button {
        background: rgba(34, 211, 238, 0.1);
        border: 1px solid rgba(34, 211, 238, 0.3);
        border-radius: 12px;
        padding: 0.75rem 1rem;
        margin: 0.5rem 0;
        color: #22d3ee;
        text-decoration: none;
        display: block;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .sample-button:hover {
        background: rgba(34, 211, 238, 0.2);
        transform: translateY(-2px);
    }
    
    /* Metric styling */
    .metric-container {
        background: rgba(30, 41, 59, 0.6);
        border-radius: 16px;
        padding: 1.5rem;
        border: 1px solid rgba(34, 211, 238, 0.2);
    }
    
    /* Loading animation */
    .stSpinner > div {
        border-color: #22d3ee transparent #22d3ee transparent;
    }
    
    /* JSON display styling */
    .stJson {
        background: rgba(15, 23, 42, 0.8);
        border-radius: 12px;
        border: 1px solid rgba(34, 211, 238, 0.2);
    }
    
    /* Custom section headers */
    .section-header {
        font-size: 1.5rem;
        font-weight: 600;
        color: #22d3ee;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid rgba(34, 211, 238, 0.3);
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# ENV SETUP
# -----------------------------
@st.cache_resource
def load_environment():
    # Load from .env.sample to match Flask app behavior
    dotenv_path = os.path.join(os.path.dirname(__file__), ".env.sample")
    load_dotenv(dotenv_path)
    
    return {
        "RAZORPAY_KEY_ID": os.getenv("RAZORPAY_KEY_ID"),
        "RAZORPAY_KEY_SECRET": os.getenv("RAZORPAY_KEY_SECRET")
    }

env_vars = load_environment()
RAZORPAY_KEY_ID = env_vars["RAZORPAY_KEY_ID"]
RAZORPAY_KEY_SECRET = env_vars["RAZORPAY_KEY_SECRET"]

# Debug: Show what credentials are loaded (first few characters only)
if RAZORPAY_KEY_ID:
    st.sidebar.success(f"✅ Razorpay Key ID: {RAZORPAY_KEY_ID[:8]}...")
else:
    st.sidebar.error("❌ Razorpay Key ID not found")

if RAZORPAY_KEY_SECRET:
    st.sidebar.success(f"✅ Razorpay Secret: {RAZORPAY_KEY_SECRET[:8]}...")
else:
    st.sidebar.error("❌ Razorpay Secret not found")

# Initialize Razorpay client
if RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET:
    try:
        razorpay_client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))
        st.sidebar.success("✅ Razorpay client initialized")
    except Exception as e:
        st.sidebar.error(f"❌ Razorpay client error: {str(e)}")
        st.stop()
else:
    st.error("⚠️ Razorpay credentials not found. Please check your .env.sample file.")
    st.stop()

# -----------------------------
# HEADER
# -----------------------------
st.markdown("""
<div class="main-header">
    <h1 class="main-title">🌍 AI Travel Planner</h1>
    <p class="main-subtitle">✨ Plan, book, and receive your itinerary via email — autonomously ✨</p>
</div>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:
    st.markdown("### 🎯 Quick Tips")
    st.markdown("""
    <div class="glass-card">
        <h4 style="color: #22d3ee; margin-bottom: 1rem;">💡 Try these prompts:</h4>
        <ul style="color: #94a3b8; line-height: 1.6;">
            <li>'Plan a 5-day trip to Dubai under ₹50,000'</li>
            <li>'Romantic getaway to Goa for 3 days'</li>
            <li>'Adventure trip to Manali with trekking'</li>
            <li>'Cultural tour of Rajasthan for a week'</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 🚀 Features")
    st.markdown("""
    <div class="glass-card">
        <div style="color: #94a3b8; line-height: 1.8;">
            <div style="margin: 0.5rem 0;"><span style="color: #22c55e;">✅</span> AI-powered itinerary generation</div>
            <div style="margin: 0.5rem 0;"><span style="color: #22c55e;">✅</span> Real-time price calculation</div>
            <div style="margin: 0.5rem 0;"><span style="color: #22c55e;">✅</span> Email delivery</div>
            <div style="margin: 0.5rem 0;"><span style="color: #22c55e;">✅</span> Secure payment integration</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# -----------------------------
# MAIN INTERFACE
# -----------------------------
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown('<h3 class="section-header">🧭 Your Trip Request</h3>', unsafe_allow_html=True)
    prompt = st.text_area(
        "Describe your ideal trip:",
        placeholder="e.g., Plan a 7-day trip to Kerala from Delhi under ₹40,000 with backwaters and hill stations",
        height=140,
        help="Be specific about destination, duration, budget, and preferences for best results!",
        key="trip_prompt"
    )

with col2:
    st.markdown('<h3 class="section-header">📧 Contact Info</h3>', unsafe_allow_html=True)
    email = st.text_input(
        "Email (optional):",
        placeholder="your@email.com",
        help="Receive your complete itinerary via email"
    )
    
    st.markdown("### �e Quick Start Templates")
    
    col2a, col2b = st.columns(2)
    with col2a:
        if st.button("�️ Breach", use_container_width=True):
            st.session_state.sample_prompt = "Plan a 5-day beach vacation to Goa under ₹25,000 with water sports and nightlife"
        if st.button("🏛️ Cultural", use_container_width=True):
            st.session_state.sample_prompt = "Plan a 4-day cultural tour of Rajasthan under ₹30,000 with palaces and local cuisine"
    
    with col2b:
        if st.button("🏔️ Adventure", use_container_width=True):
            st.session_state.sample_prompt = "Plan a 6-day adventure trip to Himachal Pradesh under ₹35,000 with trekking and camping"
        if st.button("🌴 Tropical", use_container_width=True):
            st.session_state.sample_prompt = "Plan a 7-day tropical getaway to Kerala under ₹45,000 with backwaters and spice gardens"

# Handle sample prompts
if 'sample_prompt' in st.session_state:
    prompt = st.session_state.sample_prompt
    del st.session_state.sample_prompt
    st.rerun()

# -----------------------------
# PLAN GENERATION
# -----------------------------
if st.button("✨ Plan My Trip", type="primary", use_container_width=True):
    if not prompt.strip():
        st.warning("⚠️ Please enter your travel request to get started!")
    else:
        # Initialize session state for results
        if 'trip_result' not in st.session_state:
            st.session_state.trip_result = None
            
        with st.spinner("🤖 AI is crafting your perfect itinerary..."):
            try:
                result = plan_trip_end_to_end(prompt, user_email=email)
                st.session_state.trip_result = result
                
                if email and email.strip():
                    st.success(f"✅ Trip planned successfully! Itinerary sent to {email}")
                else:
                    st.success("✅ Trip planned successfully!")
                    
            except Exception as e:
                st.error(f"❌ Error generating trip plan: {str(e)}")
                st.session_state.trip_result = None

# -----------------------------
# DISPLAY RESULTS
# -----------------------------
if st.session_state.get('trip_result'):
    result = st.session_state.trip_result
    total_price = float(result.get("total_price", 0))
    
    # Price Display
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown(f"""
        <div class="price-card">
            <h3 style="color: #22d3ee; margin-bottom: 1rem; font-size: 1.5rem;">💰 Total Trip Cost</h3>
            <div class="price-amount">₹{total_price:,.0f}</div>
            <p style="color: #94a3b8; margin-top: 1rem; position: relative; z-index: 1;">All-inclusive estimated cost</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Itinerary Display
    st.markdown('<h3 class="section-header">📋 Complete Itinerary</h3>', unsafe_allow_html=True)
    if "itinerary_html" in result and result["itinerary_html"]:
        st.markdown("""
        <div class="glass-card">
            <div style="max-height: 600px; overflow-y: auto; padding: 1rem;">
        """, unsafe_allow_html=True)
        st.components.v1.html(result["itinerary_html"], height=600, scrolling=True)
        st.markdown("</div></div>", unsafe_allow_html=True)
    else:
        st.info("No detailed itinerary available.")
    
    # Trip Details in Expandable Sections
    col1, col2 = st.columns(2)
    
    with col1:
        with st.expander("✈️ Flight Details", expanded=False):
            if result.get("flights"):
                for i, flight in enumerate(result["flights"], 1):
                    st.json(flight)
            else:
                st.info("No flight details available")
        
        with st.expander("🎯 Activities", expanded=False):
            if result.get("activities"):
                for i, activity in enumerate(result["activities"], 1):
                    st.json(activity)
            else:
                st.info("No activities available")
    
    with col2:
        with st.expander("🏨 Hotel Details", expanded=False):
            if result.get("hotels"):
                for i, hotel in enumerate(result["hotels"], 1):
                    st.json(hotel)
            else:
                st.info("No hotel details available")
        
        with st.expander("📝 Booking Summary", expanded=False):
            if result.get("bookings"):
                st.json(result["bookings"])
            else:
                st.info("No booking details available")
    
    # Payment Section
    if total_price > 0:
        st.markdown("---")
        st.markdown('<h3 class="section-header">💳 Secure Payment</h3>', unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div class="glass-card" style="text-align: center;">
                <h4 style="color: #22d3ee; margin-bottom: 1rem;">🔒 Test Environment</h4>
                <p style="color: #94a3b8; margin-bottom: 1rem;">Use test card: <strong style="color: #22c55e;">4111 1111 1111 1111</strong></p>
                <p style="color: #94a3b8; font-size: 0.9rem;">Any future expiry date and CVV will work</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("💳 Pay Now with Razorpay", type="primary", use_container_width=True):
                with st.spinner("🔄 Creating secure payment order..."):
                    try:
                        # Debug: Show what we're trying to create
                        st.info(f"Creating order for ₹{total_price:,.0f} (Amount: {int(total_price * 100)} paise)")
                        
                        order = razorpay_client.order.create({
                            "amount": int(total_price * 100),
                            "currency": "INR",
                            "payment_capture": 1,
                        })
                        
                        st.success("✅ Payment order created successfully!")
                        st.json({"order_id": order["id"], "amount": order["amount"], "currency": order["currency"]})
                        
                        # Enhanced Razorpay Checkout Integration
                        checkout_html = f"""
                        <html>
                        <head>
                            <script src="https://checkout.razorpay.com/v1/checkout.js"></script>
                            <style>
                                body {{
                                    font-family: 'Inter', sans-serif;
                                    background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
                                    margin: 0;
                                    padding: 20px;
                                }}
                                .payment-container {{
                                    background: rgba(30, 41, 59, 0.8);
                                    backdrop-filter: blur(10px);
                                    border: 1px solid rgba(34, 211, 238, 0.3);
                                    border-radius: 20px;
                                    padding: 2rem;
                                    text-align: center;
                                    max-width: 400px;
                                    margin: 0 auto;
                                }}
                                .payment-btn {{
                                    background: linear-gradient(135deg, #22c55e 0%, #16a34a 100%);
                                    color: white;
                                    border: none;
                                    padding: 15px 30px;
                                    border-radius: 16px;
                                    font-size: 16px;
                                    font-weight: 600;
                                    cursor: pointer;
                                    transition: all 0.3s ease;
                                    box-shadow: 0 4px 15px rgba(34, 197, 94, 0.3);
                                }}
                                .payment-btn:hover {{
                                    transform: translateY(-2px);
                                    box-shadow: 0 8px 25px rgba(34, 197, 94, 0.4);
                                }}
                                .amount {{
                                    font-size: 2rem;
                                    font-weight: 700;
                                    color: #22d3ee;
                                    margin: 1rem 0;
                                }}
                            </style>
                        </head>
                        <body>
                            <div class="payment-container">
                                <h3 style="color: #22d3ee; margin-bottom: 1rem;">🔒 Secure Payment Gateway</h3>
                                <div class="amount">₹{total_price:,.0f}</div>
                                <p style="color: #94a3b8; margin-bottom: 2rem;">Complete your booking payment</p>
                                <button id="pay-btn" class="payment-btn">
                                    💳 Complete Payment
                                </button>
                            </div>
                            <script>
                                document.getElementById('pay-btn').onclick = function(e) {{
                                    var options = {{
                                        "key": "{RAZORPAY_KEY_ID}",
                                        "amount": "{int(total_price * 100)}",
                                        "currency": "INR",
                                        "name": "AI Travel Planner",
                                        "description": "Trip Booking Payment",
                                        "order_id": "{order['id']}",
                                        "theme": {{"color": "#22d3ee"}},
                                        "handler": function (response) {{
                                            alert("✅ Payment Successful!\\n\\nPayment ID: " + response.razorpay_payment_id + "\\nOrder ID: " + response.razorpay_order_id + "\\n\\nYour booking is confirmed!");
                                        }},
                                        "modal": {{
                                            "ondismiss": function() {{
                                                console.log("Payment window closed");
                                            }}
                                        }}
                                    }};
                                    var rzp = new Razorpay(options);
                                    rzp.open();
                                    e.preventDefault();
                                }}
                            </script>
                        </body>
                        </html>
                        """
                        st.components.v1.html(checkout_html, height=300)
                        
                    except Exception as e:
                        st.error(f"⚠️ Payment setup failed: {str(e)}")
                        st.error(f"Error type: {type(e).__name__}")
                        
                        # Show debug info
                        st.info("Debug Info:")
                        st.code(f"""
Key ID: {RAZORPAY_KEY_ID[:8]}...
Key Secret: {RAZORPAY_KEY_SECRET[:8]}...
Amount: {int(total_price * 100)} paise
                        """)

# -----------------------------
# FOOTER
# -----------------------------
st.markdown("---")
st.markdown("""
<div class="glass-card" style="text-align: center; margin-top: 3rem;">
    <div style="display: flex; justify-content: center; align-items: center; gap: 2rem; flex-wrap: wrap;">
        <div style="color: #94a3b8;">
            <span style="color: #22d3ee;">⚡</span> Powered by <strong style="color: #22d3ee;">Gemini AI</strong>
        </div>
        <div style="color: #94a3b8;">
            <span style="color: #22c55e;">🔒</span> Secured by <strong style="color: #22c55e;">Razorpay</strong>
        </div>
        <div style="color: #94a3b8;">
            <span style="color: #f59e0b;">📧</span> Email by <strong style="color: #f59e0b;">SMTP</strong>
        </div>
    </div>
    <div style="margin-top: 1.5rem; padding-top: 1.5rem; border-top: 1px solid rgba(34, 211, 238, 0.2);">
        <p style="color: #64748b; margin: 0;">Built with ❤️ using <strong>Flask • LangChain • Streamlit</strong></p>
    </div>
</div>
""", unsafe_allow_html=True)





