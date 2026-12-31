
from typing import Literal

from pydantic import BaseModel, Field


class FileWriterValidationOutput(BaseModel):
    validation_status: Literal[
        "valid",
        "invalid",
    ]

    validation_errors: list[str] = Field(
        default_factory=list
    )

    validated_file_count: int = 0

    validation_approved: bool = False
