from graph import build_graph

def main():
    print("\n" + "=" * 62)
    print("        SMART ORDER SUPPORT AGENT — DAY 7")
    print("=" * 62)
    print("Ask about an order, refund eligibility, delivery, or support.")
    print("Type 'exit' to stop.\n")

    agent = build_graph()
    conversation_id = "day7-local-session"

    while True:
        user_text = input("You: ").strip()
        if user_text.lower() in {"exit", "quit", "bye"}:
            print("Agent: Thank you for contacting support. Goodbye!")
            break
        if not user_text:
            continue

        result = agent.invoke({
            "user_message": user_text,
            "intent": "",
            "order_id": "",
            "tool_result": {},
            "response": "",
            "needs_human": False,
        }, config={"configurable": {"thread_id": conversation_id}})

        print(f"\nAgent: {result['response']}")
        if result.get("needs_human"):
            print("[A support ticket was created for human follow-up.]")
        print()

if __name__ == "__main__":
    main()
