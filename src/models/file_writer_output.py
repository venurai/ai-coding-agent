
from typing import Literal

from pydantic import BaseModel, Field


class FileWriteResult(BaseModel):
    file_path: str
    status: Literal["written", "failed"]
    error: str | None = None


class FileWriterOutput(BaseModel):
    project_path: str

    write_status: Literal[
        "completed",
        "partial",
        "failed",
    ]

    total_files: int = 0
    successful_files: int = 0
    failed_files: int = 0

    file_results: list[FileWriteResult] = Field(
        default_factory=list
    )

    write_errors: list[str] = Field(
        default_factory=list
    )
