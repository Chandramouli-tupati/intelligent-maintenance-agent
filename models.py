from typing import Literal
from pydantic import BaseModel, Field


class ComplaintClassification(BaseModel):
    complaint: str = Field(min_length=1)

    category: Literal[
        "Electrical",
        "Mechanical",
        "Sensor",
        "Unknown"
    ]

    priority: Literal[
        "High",
        "Medium",
        "Low"
    ]