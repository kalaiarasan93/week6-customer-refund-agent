
# Customer Refund Agent - Tool Registry

# Sample order information
ORDERS = {
    1042: {
        "order_id": 1042,
        "customer_id": 5,
        "amount": 2500,
        "status": "Delivered",
        "days_since_delivery": 5
    }
}

# Sample customer information
CUSTOMERS = {
    5: {
        "customer_id": 5,
        "name": "Customer 5",
        "email": "customer5@example.com"
    }
}


# TOOL 1: Get order details
def get_order(order_id: int):
    return ORDERS.get(order_id, {"error": "Order not found"})


# TOOL 2: Get customer details
def get_customer(customer_id: int):
    return CUSTOMERS.get(
        customer_id,
        {"error": "Customer not found"}
    )


# TOOL 3: Check refund policy
def check_policy(order_id: int):
    order = ORDERS.get(order_id)

    if not order:
        return {"eligible": False, "reason": "Order not found"}

    if order["days_since_delivery"] <= 7:
        return {"eligible": True, "reason": "Within 7-day refund period"}

    return {"eligible": False, "reason": "Refund period expired"}


# TOOL 4: Draft customer email
def draft_email(customer_id: int, text: str):
    customer = CUSTOMERS.get(customer_id)

    if not customer:
        return {"error": "Customer not found"}

    return {
        "to": customer["email"],
        "message": text,
        "status": "Draft created"
    }


# TOOL 5: Issue refund
def issue_refund(order_id: int, amount: float):
    return {
        "order_id": order_id,
        "amount": amount,
        "status": "PENDING APPROVAL",
        "message": "Human approval required before refund"
    }


# Tool registry with schemas and risk levels
TOOL_REGISTRY = {
    "get_order": {
        "function": get_order,
        "schema": {"order_id": "integer"},
        "risk": "READ"
    },
    "get_customer": {
        "function": get_customer,
        "schema": {"customer_id": "integer"},
        "risk": "READ"
    },
    "check_policy": {
        "function": check_policy,
        "schema": {"order_id": "integer"},
        "risk": "READ"
    },
    "draft_email": {
        "function": draft_email,
        "schema": {
            "customer_id": "integer",
            "text": "string"
        },
        "risk": "WRITE"
    },
    "issue_refund": {
        "function": issue_refund,
        "schema": {
            "order_id": "integer",
            "amount": "number"
        },
        "risk": "DELETE/SEND"
    }
}
