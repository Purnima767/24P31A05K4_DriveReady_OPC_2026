import csv
from pathlib import Path
from datetime import datetime, timezone

DATA_DIR = Path(__file__).parent / "Data" / "Data"
ORDERS_FILE = DATA_DIR / "orders.csv"
TICKETS_FILE = DATA_DIR / "support_tickets.csv"

def _read_orders():
    if not ORDERS_FILE.exists():
        return []
    with ORDERS_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def find_order(order_id: str):
    """Look up one order from the local CSV dataset."""
    for order in _read_orders():
        if order["order_id"].upper() == order_id.upper():
            return {
                "found": True,
                "order_id": order["order_id"],
                "customer": order["customer"],
                "item": order["item"],
                "status": order["status"],
                "expected_delivery": order["expected_delivery"],
                "amount": order["amount"],
                "message": (
                    f"Order {order['order_id']} for {order['item']} is "
                    f"{order['status']}. Expected delivery: "
                    f"{order['expected_delivery']}. Order amount: ₹{order['amount']}."
                ),
            }
    return {
        "found": False,
        "message": f"I couldn't find order {order_id}. Please check the ID and try again."
    }

def check_refund_eligibility(order_id: str):
    """Apply the sample store's explicit refund rules."""
    order_result = find_order(order_id)
    if not order_result["found"]:
        return order_result

    order = next(row for row in _read_orders() if row["order_id"] == order_id)
    if order["status"].lower() == "delivered" and order["return_eligible"].lower() == "yes":
        return {
            "found": True,
            "eligible": True,
            "order_id": order_id,
            "message": (
                f"Order {order_id} is eligible to request a refund under the sample "
                "store policy. This is not an automatic refund approval; a support "
                "team member must review the request."
            ),
        }
    return {
        "found": True,
        "eligible": False,
        "order_id": order_id,
        "message": (
            f"Order {order_id} is not currently eligible for a refund in this demo. "
            "Only delivered orders marked return-eligible can request a refund."
        ),
    }

def create_support_ticket(message: str, order_id: str = ""):
    """Save a support request to a CSV file for human follow-up."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    file_exists = TICKETS_FILE.exists()
    ticket_id = f"TKT-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S%f')}"
    with TICKETS_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=["ticket_id", "created_at_utc", "order_id", "message", "status"]
        )
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "ticket_id": ticket_id,
            "created_at_utc": datetime.now(timezone.utc).isoformat(),
            "order_id": order_id,
            "message": message,
            "status": "OPEN",
        })
    return {
        "ticket_created": True,
        "ticket_id": ticket_id,
        "message": f"I've created support ticket {ticket_id}. A human support team member can follow up."
    }

def get_faq_answer(message: str):
    """Answer common questions from a small, fixed knowledge base."""
    text = message.lower()
    if any(word in text for word in ["shipping", "delivery time", "how long"]):
        answer = "Standard delivery in this demo usually takes 3–5 business days."
    elif any(word in text for word in ["payment", "pay", "upi", "card"]):
        answer = "This demo supports the idea of UPI, card, and cash-on-delivery payment options; no real payment is processed."
    elif any(word in text for word in ["cancel", "cancellation"]):
        answer = "For this demo, cancellation requests need support-team review. Share your order ID or ask for a human agent."
    elif any(word in text for word in ["hello", "hi", "hey"]):
        answer = "Hello! I can check an order, explain refund eligibility, answer store FAQs, or create a support ticket."
    else:
        answer = "I can help with order tracking, refund eligibility, delivery FAQs, or a human-support ticket. What would you like to do?"
    return {"message": answer}
