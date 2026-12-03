import os
from typing import TypedDict, Any
from langgraph.graph import StateGraph, END
from tools import (
    find_order,
    check_refund_eligibility,
    create_support_ticket,
    get_faq_answer,
)

class SupportState(TypedDict, total=False):
    user_message: str
    intent: str
    order_id: str
    tool_result: dict[str, Any]
    response: str
    needs_human: bool

def route_request(state: SupportState):
    """Detect the customer's goal and extract an order ID."""
    message = state.get("user_message", "").lower()
    import re
    match = re.search(r"\bORD-\d{4}\b", state.get("user_message", ""), re.I)
    order_id = match.group(0).upper() if match else ""

    if any(word in message for word in ["refund", "return", "money back"]):
        intent = "refund"
    elif any(word in message for word in ["order", "delivery", "delivered", "track", "shipment", "where is"]):
        intent = "order_status"
    elif any(word in message for word in ["human", "agent", "manager", "complaint", "escalate", "talk to someone"]):
        intent = "human_support"
    else:
        intent = "faq"

    return {"intent": intent, "order_id": order_id}

def execute_action(state: SupportState):
    """Run the business tool selected by the routing node."""
    intent = state.get("intent", "")
    message = state.get("user_message", "")
    order_id = state.get("order_id", "")

    if intent == "order_status":
        result = find_order(order_id) if order_id else {
            "found": False,
            "message": "Please share your order ID in this format: ORD-1001."
        }
    elif intent == "refund":
        result = check_refund_eligibility(order_id) if order_id else {
            "found": False,
            "message": "Please share your order ID (for example, ORD-1001) so I can check the refund policy."
        }
    elif intent == "human_support":
        result = create_support_ticket(message, order_id)
    else:
        result = get_faq_answer(message)

    return {"tool_result": result, "needs_human": bool(result.get("ticket_created", False))}

def generate_response(state: SupportState):
    """Use a local Ollama model when available; otherwise use a reliable fallback."""
    result = state.get("tool_result", {})
    intent = state.get("intent", "faq")
    user_message = state.get("user_message", "")

    fallback = result.get("message", "I couldn't complete that request. Please try again.")
    try:
        from langchain_ollama import ChatOllama
        model_name = os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")
        llm = ChatOllama(model=model_name, temperature=0.2)
        prompt = (
            "You are a polite, concise e-commerce customer-support assistant. "
            "Use only the verified tool result below. Never invent order details, "
            "refund approvals, dates, or policies. If information is missing, ask "
            "one clear question. Keep the answer under 100 words.\n\n"
            f"Customer message: {user_message}\n"
            f"Detected intent: {intent}\n"
            f"Verified tool result: {result}\n"
        )
        answer = llm.invoke(prompt).content
        if isinstance(answer, list):
            answer = " ".join(str(part) for part in answer)
        response = str(answer).strip() or fallback
    except Exception:
        response = fallback

    return {"response": response}

def build_graph():
    workflow = StateGraph(SupportState)
    workflow.add_node("route_request", route_request)
    workflow.add_node("execute_action", execute_action)
    workflow.add_node("generate_response", generate_response)

    workflow.set_entry_point("route_request")
    workflow.add_edge("route_request", "execute_action")
    workflow.add_edge("execute_action", "generate_response")
    workflow.add_edge("generate_response", END)

    return workflow.compile()
