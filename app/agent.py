
import json
import uuid
from datetime import datetime
from pathlib import Path

from app.tools import TOOL_REGISTRY


MAX_ITERATIONS = 8

AUDIT_FILE = Path("data/audit.jsonl")


def mask_email(email):
    if not email or "@" not in email:
        return email

    name, domain = email.split("@", 1)
    return name[:1] + "***@" + domain


def write_audit(step, thought, action, action_input, observation):
    AUDIT_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Mask email addresses before saving audit records
    if isinstance(observation, dict) and "to" in observation:
        observation = observation.copy()
        observation["to"] = mask_email(observation["to"])

    record = {
        "run_id": RUN_ID,
        "timestamp": datetime.now().isoformat(),
        "step": step,
        "thought": thought,
        "action": action,
        "action_input": action_input,
        "observation": observation,
        "tokens": 0
    }

    with open(AUDIT_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")


RUN_ID = str(uuid.uuid4())


def run_agent(order_id, customer_id):
    print("\nCustomer Refund Agent Started")

    steps = [
        ("get_order", {"order_id": order_id},
         "Retrieve order details"),

        ("check_policy", {"order_id": order_id},
         "Check refund eligibility"),

        ("issue_refund", {
            "order_id": order_id,
            "amount": 2500
        }, "Request human approval for refund")
    ]

    for step, (tool_name, inputs, thought) in enumerate(steps, start=1):

        if step > MAX_ITERATIONS:
            print("Maximum iterations reached")
            break

        tool = TOOL_REGISTRY[tool_name]

        observation = tool["function"](**inputs)

        write_audit(
            step,
            thought,
            tool_name,
            inputs,
            observation
        )

        print(f"\nStep {step}: {tool_name}")
        print("Observation:", observation)

        if tool_name == "check_policy":
            if not observation.get("eligible"):
                print("\nRefund rejected by policy.")
                return "Refund not eligible"

        if tool_name == "issue_refund":
            print("\nFinal Answer: PENDING APPROVAL")
            return "Pending human approval"

    return "Agent completed"


if __name__ == "__main__":
    result = run_agent(
        order_id=1042,
        customer_id=5
    )

    print("\nAgent Result:", result)
