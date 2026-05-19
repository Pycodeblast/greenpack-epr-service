from pydantic import BaseModel, field_validator
from typing import Dict
import re


class DeclarationRequest(BaseModel):
    producer_id: str
    month: str
    declared_quantities_kg: Dict[str, float]

    @field_validator("month")
    @classmethod
    def validate_month(cls, value):

        if not re.match(r"^\d{4}-\d{2}$", value):
            raise ValueError("Month must be in YYYY-MM format")

        return value

    @field_validator("declared_quantities_kg")
    @classmethod
    def validate_quantities(cls, value):

        for category, quantity in value.items():

            if quantity < 0:
                raise ValueError(
                    f"{category} cannot have negative quantity"
                )

        return value