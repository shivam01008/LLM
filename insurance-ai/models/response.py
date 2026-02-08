from pydantic import BaseModel
from typing import Optional


class InsuranceResponse(BaseModel):
    policy_number: Optional[str]
    vehicle_number: Optional[str]
    expiry_date: Optional[str]
    is_valid: bool
    confidence: int
