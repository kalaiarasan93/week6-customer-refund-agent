# Refund Specialist Agent
def refund_agent(message):
    return {
        "agent": "refund",
        "response": "I can help you with your refund request."
    }


# Order Status Specialist Agent
def order_status_agent(message):
    return {
        "agent": "order-status",
        "response": "I can help you check your order status."
    }


# General Information Specialist Agent
def general_info_agent(message):
    return {
        "agent": "general-info",
        "response": "I can help you with general information."
    }


# Router
def route_request(message):
    text = message.lower()

    refund_words = ["refund", "return", "money back"]
    order_words = [
        "order status",
        "track order",
        "track my order",
        "delivery",
        "shipment"
    ]

    if any(word in text for word in refund_words):
        return refund_agent(message)

    elif any(word in text for word in order_words):
        return order_status_agent(message)

    else:
        return general_info_agent(message)


# Test with 9 requests
if __name__ == "__main__":

    test_cases = [
        ("I want a refund", "refund"),
        ("Please return my money", "refund"),
        ("I need my money back", "refund"),
        ("Check my order status", "order-status"),
        ("Track my order", "order-status"),
        ("When will my delivery arrive?", "order-status"),
        ("What are your business hours?", "general-info"),
        ("Tell me about your company", "general-info"),
        ("How can I contact customer support?", "general-info")
    ]

    correct = 0

    for message, expected in test_cases:
        result = route_request(message)
        actual = result["agent"]

        if actual == expected:
            correct += 1

        print("Request:", message)
        print("Expected:", expected)
        print("Actual:", actual)
        print("Result:", "PASS" if actual == expected else "FAIL")
        print("-" * 40)

    print("Routing Accuracy:", correct, "/", len(test_cases))
    print("Accuracy Percentage:", correct / len(test_cases) * 100, "%")