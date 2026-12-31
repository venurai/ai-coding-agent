from typing import Literal

from pydantic import BaseModel, Field


class ProjectDestinationOutput(BaseModel):
    parent_directory: str = Field(
        default="",
        description="User-selected parent directory.",
    )

    project_name: str = Field(
        default="",
        description="Planner-generated project name.",
    )

    project_path: str | None = Field(
        default=None,
        description="Final project destination path.",
    )

    destination_status: Literal[
        "valid",
        "invalid",
        "already_exists",
    ]

    destination_errors: list[str] = Field(
        default_factory=list,
        description="Destination validation errors.",
    )

    destination_approved: bool = False