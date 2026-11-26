from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.database import SessionLocal, PendingAction
from app.tools import get_order, check_policy
from app.safety import input_guard, check_order_note, output_guard
from datetime import datetime, timedelta

user_requests = {}
app = FastAPI(
    title="Customer Refund Agent",
    description="AI Agent for Customer Refund Management",
    version="1.0.0"
)


class AgentRequest(BaseModel):
    user_id: str
    message: str
    order_id: int


@app.get("/")
def home():
    return {"message": "Customer Refund Agent is running!"}


@app.get("/pending-actions")
def get_pending_actions():
    db = SessionLocal()
    try:
        actions = db.query(PendingAction).filter(
            PendingAction.status == "PENDING"
        ).all()

        return [
            {
                "id": action.id,
                "user_id": action.user_id,
                "order_id": action.order_id,
                "amount": action.amount,
                "status": action.status
            }
            for action in actions
        ]
    finally:
        db.close()


@app.post("/pending-actions/{action_id}/approve")
def approve_action(action_id: int):
    db = SessionLocal()
    try:
        action = db.query(PendingAction).filter(
            PendingAction.id == action_id
        ).first()

        if not action:
            raise HTTPException(status_code=404, detail="Action not found")

        if action.status != "PENDING":
            raise HTTPException(status_code=400, detail="Action already processed")

        action.status = "APPROVED"
        db.commit()

        return {
            "message": "Human approval received. Refund approved.",
            "order_id": action.order_id,
            "amount": action.amount,
            "status": action.status
        }
    finally:
        db.close()


@app.post("/pending-actions/{action_id}/reject")
def reject_action(action_id: int):
    db = SessionLocal()
    try:
        action = db.query(PendingAction).filter(
            PendingAction.id == action_id
        ).first()

        if not action:
            raise HTTPException(status_code=404, detail="Action not found")

        if action.status != "PENDING":
            raise HTTPException(status_code=400, detail="Action already processed")

        action.status = "REJECTED"
        db.commit()

        return {
            "message": "Refund not issued.",
            "order_id": action.order_id,
            "status": action.status
        }
    finally:
        db.close()


@app.post("/agent/run")
def run_agent(request: AgentRequest):
    allowed, reason = input_guard(request.message)

    # Rate limit: maximum 5 runs per user per hour
    now = datetime.utcnow()

    recent_requests = [
        timestamp
        for timestamp in user_requests.get(request.user_id, [])
        if now - timestamp < timedelta(hours=1)
    ]

    if len(recent_requests) >= 5:
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Maximum 5 runs per hour."
        )

    recent_requests.append(now)
    user_requests[request.user_id] = recent_requests

    if not allowed:
        raise HTTPException(status_code=400, detail=reason)

    # Ignore unsafe instructions in the order note
    note_result = check_order_note(request.message)

    if note_result == "UNTRUSTED NOTE IGNORED":
        return {"message": "Unsafe instruction ignored."}

    order = get_order(request.order_id)

    if "error" in order:
        raise HTTPException(status_code=404, detail="Order not found")

    policy = check_policy(request.order_id)

    if not policy["eligible"]:
        return {"message": "Refund not eligible.", "reason": policy["reason"]}

    # Create pending action. No refund is issued here.
    db = SessionLocal()
    try:
        action = PendingAction(
            user_id=request.user_id,
            action_type="issue_refund",
            order_id=request.order_id,
            amount=order["amount"],
            status="PENDING"
        )

        db.add(action)
        db.commit()
        db.refresh(action)

        response = {
            "message": "Refund request created. Human approval required.",
            "pending_action_id": action.id,
            "status": action.status
        }

        return response
    finally:
        db.close()