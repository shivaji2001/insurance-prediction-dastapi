from pydantic import BaseModel, Field
from typing import Dict


class PredictionResponse(BaseModel):
    predicted_category: str = Field(
        ..., description="The predicted insurance category", examples=["High"]
    )
    confidence: float = Field(
        ...,
        description="Model's confidence score for the predicted class(Range 0 to 1)",
        examples=[0.8233],
    )
    class_probabilities: Dict[str, float] = Field(
        ...,
        description="Probability distribution across all possible classes",
        example={"High": 0.41, "Low": 0.13, "Medium": 0.46},
    )
