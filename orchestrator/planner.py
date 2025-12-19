from agents.llm import get_gemini_llm
from agents.schemas import TripResult
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from services.payment import create_order
from services.emailer import send_itinerary_email
import os
from datetime import datetime, timedelta
import re

def parse_start_date(user_prompt: str) -> datetime:
    """Extract start date from prompt or return today if not mentioned"""
    today = datetime.today()

    # Check for explicit date first: "from YYYY-MM-DD"
    match = re.search(r'from (\d{4}-\d{2}-\d{2})', user_prompt)
    if match:
        try:
            return datetime.strptime(match.group(1), "%Y-%m-%d")
        except ValueError:
            pass

    # Check for 'from next month'
    if re.search(r'next month', user_prompt, re.I):
        month = today.month + 1 if today.month < 12 else 1
        year = today.year if today.month < 12 else today.year + 1
        day = min(today.day, 28)  # avoid invalid dates
        return datetime(year, month, day)

    # Default: start from today
    return today


def plan_trip_end_to_end(user_prompt: str, user_email: str = None):
    # --- Determine dynamic start date ---
    start_date = parse_start_date(user_prompt)
    start_date_str = start_date.strftime("%Y-%m-%d")

    # --- Setup LLM and parser ---
    llm = get_gemini_llm()
    parser = PydanticOutputParser(pydantic_object=TripResult)

    fmt_instructions = parser.get_format_instructions()
    escaped_instructions = fmt_instructions.replace("{", "{{").replace("}", "}}")

    # Build structured prompt
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a precise travel planner. Return ONLY JSON following the schema."),
        ("human", f"""
User prompt: {{prompt}}
Start trip from: {start_date_str}
Schema:
{escaped_instructions}
""")
    ])

    # --- Run chain safely ---
    try:
        chain = prompt | llm | parser
        result: TripResult = chain.invoke({"prompt": user_prompt})
    except Exception as e:
        print(f"⚠️ LLM failed: {e}")
        return {
            "total_price": 0,
            "flights": [],
            "hotels": [],
            "activities": [],
            "bookings": [],
            "itinerary_html": "<p>Unable to generate itinerary.</p>",
            "error": str(e)
        }

    result_dict = result.dict()

    # --- Calculate total price dynamically ---
    total_price = 0
    
    # First try to extract from itinerary HTML if it contains cost breakdown
    itinerary_html = result_dict.get("itinerary_html", "")
    if any(keyword in itinerary_html for keyword in ["Total Estimated Cost:", "TOTAL ESTIMATED COST:", "Grand Total Estimated Cost:", "Total Cost:", "Budget:"]):
        # Look for patterns like "INR 36,000" or "₹36,000"
        cost_patterns = [
            r"Total Estimated Cost:\s*INR\s*([\d,]+)",
            r"TOTAL ESTIMATED COST:\s*([\d,]+)\s*INR",
            r"Grand Total Estimated Cost:\s*INR\s*([\d,]+)",
            r"Total Cost:\s*INR\s*([\d,]+)",
            r"Budget:\s*INR\s*([\d,]+)",
            r"Total Estimated Cost:\s*₹\s*([\d,]+)",
            r"Grand Total Estimated Cost:\s*₹\s*([\d,]+)",
            r"Total Cost:\s*₹\s*([\d,]+)",
            r"TOTAL ESTIMATED COST:\s*₹\s*([\d,]+)",
            r"Budget:\s*₹\s*([\d,]+)"
        ]
        for pattern in cost_patterns:
            match = re.search(pattern, itinerary_html)
            if match:
                try:
                    total_price = float(match.group(1).replace(",", ""))
                    print(f"💰 Extracted total from itinerary using pattern '{pattern}': {total_price} INR")
                    break
                except Exception as e:
                    print(f"⚠️ Failed to parse price from match: {match.group(1)}, error: {e}")
                    pass
        
        if total_price == 0:
            print(f"⚠️ No price pattern matched in itinerary. Available text: {itinerary_html[:200]}...")
            # Try a more general approach - find any large number near "INR"
            general_patterns = [
                r"INR\s*([\d,]+)",  # INR 44,000
                r"([\d,]+)\s*INR",  # 44,000 INR
                r"₹\s*([\d,]+)",    # ₹44,000
                r"([\d,]+)\s*₹"     # 44,000₹
            ]
            for pattern in general_patterns:
                matches = re.findall(pattern, itinerary_html)
                if matches:
                    # Take the largest number found
                    numbers = []
                    for match in matches:
                        try:
                            num = float(match.replace(",", ""))
                            if num > 1000:  # Only consider amounts > 1000
                                numbers.append(num)
                        except:
                            pass
                    if numbers:
                        total_price = max(numbers)
                        print(f"💰 Extracted largest amount from general pattern: {total_price} INR")
                        break
    
    # If no price found in itinerary, try individual items
    if total_price == 0:
        for k in ["flights", "hotels", "activities"]:
            for item in result_dict.get(k, []):
                # Try multiple price field names
                price = item.get("price", 0) or item.get("price_usd", 0) or item.get("price_inr", 0) or item.get("estimated_cost_usd", 0)
                original_price = price
                if isinstance(price, str):
                    try:
                        # Remove currency symbols and convert to float
                        price = float(price.replace(",", "").replace("₹", "").replace("$", "").strip())
                    except:
                        price = 0
                # Convert USD to INR if needed (approximate rate)
                if "price_usd" in item or "estimated_cost_usd" in item:
                    price = price * 83  # USD to INR conversion
                print(f"💰 {k} item price: {original_price} -> {price} INR")
                total_price += price
    
    print(f"💰 Final calculated price: {total_price} INR")
    result_dict["total_price"] = total_price

    # --- Razorpay Payment Integration ---
    if total_price > 0:
        try:
            order = create_order(total_price)
            result_dict["payment"] = {
                "razorpay_key_id": os.getenv("RAZORPAY_KEY_ID"),
                "order_id": order["id"],
                "amount": order["amount"],
                "currency": order["currency"]
            }
        except Exception as e:
            print(f"⚠️ Razorpay order creation failed: {e}")
            result_dict["payment"] = {"error": str(e)}

    # --- Make itinerary dates dynamic in HTML ---
    if "itinerary_html" in result_dict:
        itinerary = result_dict["itinerary_html"]
        for i in range(30):
            day_date = (start_date + timedelta(days=i)).strftime("%Y-%m-%d")
            itinerary = re.sub(
                rf"Day {i+1} \(\d{{4}}-\d{{2}}-\d{{2}}\)",
                f"Day {i+1} ({day_date})",
                itinerary
            )
        result_dict["itinerary_html"] = itinerary

    # --- Email Itinerary ---
    if user_email:
        try:
            send_itinerary_email(user_email, result_dict.get("itinerary_html", ""))
        except Exception as e:
            print(f"⚠️ Email failed: {e}")

    return result_dict