from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from abc import ABC, abstractmethod
from typing import Dict

router = APIRouter(prefix="/billing", tags=["billing"])

class PaymentGateway(ABC):
    @abstractmethod
    def create_subscription(self, customer_email: str, plan_name: str) -> Dict[str, str]:
        pass

class RazorpayGateway(PaymentGateway):
    def create_subscription(self, customer_email: str, plan_name: str) -> Dict[str, str]:
        return {"gateway": "Razorpay", "subscription_id": "sub_rzp_mock_12345", "status": "created"}

class StripeGateway(PaymentGateway):
    def create_subscription(self, customer_email: str, plan_name: str) -> Dict[str, str]:
        return {"gateway": "Stripe", "subscription_id": "sub_stripe_mock_12345", "status": "created"}

class CashfreeGateway(PaymentGateway):
    def create_subscription(self, customer_email: str, plan_name: str) -> Dict[str, str]:
        return {"gateway": "Cashfree", "subscription_id": "sub_cashfree_mock_12345", "status": "created"}

def get_gateway(provider: str) -> PaymentGateway:
    prov = provider.lower()
    if prov == "razorpay":
        return RazorpayGateway()
    elif prov == "stripe":
        return StripeGateway()
    elif prov == "cashfree":
        return CashfreeGateway()
    raise HTTPException(status_code=400, detail=f"Unsupported payment provider: {provider}")

class SubscriptionRequest(BaseModel):
    email: str
    plan: str
    provider: str # razorpay, stripe, cashfree

@router.post("/subscribe")
def subscribe(req: SubscriptionRequest):
    gateway = get_gateway(req.provider)
    res = gateway.create_subscription(req.email, req.plan)
    return {"message": "Subscription order initialized", "details": res}
