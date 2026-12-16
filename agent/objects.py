
from pydantic import BaseModel, Field


class Answer(BaseModel):
    answer: str = Field(
        description="The answer that is needed for the user question"
    )

    conversation: bool = Field(
        description=(
            "Whether the conversation should continue. "
            "True if more information is needed. "
            "False if the refund decision is complete."
        ),
        default=True
    )


class PurchaseItem(BaseModel):
    name: str = Field(
        description="Name of the item purchased"
    )
