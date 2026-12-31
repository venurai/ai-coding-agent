
from typing import Literal

from pydantic import BaseModel, Field


class GeneratedFile(BaseModel):
    file_path: str = Field(
        min_length=1,
        description=(
            "Relative file path from the project root. "
            "For example: src/main/java/com/example/Employee.java"
        ),
    )

    file_name: str = Field(
        min_length=1,
        description="Name of the generated file, including its extension.",
    )

    file_type: str = Field(
        min_length=1,
        description="File type such as java, xml, yaml, or properties.",
    )

    content: str = Field(
        min_length=1,
        description="Complete source code or configuration content of the file.",
    )

    description: str = Field(
        min_length=1,
        description="Brief explanation of the purpose of the generated file.",
    )

    task_id: int | None = Field(
        default=None,
        description=(
            "Implementation task ID associated with this generated file, "
            "if applicable."
        ),
    )


class CodeGeneratorOutput(BaseModel):
    generated_files: list[GeneratedFile] = Field(
        min_length=1,
        description="List of files generated for the application.",
    )

    generation_status: Literal[
        "completed",
        "failed",
        "partial",
    ] = Field(
        description="Overall result of the code generation process.",
    )

    generation_errors: list[str] = Field(
        default_factory=list,
        description="Errors encountered during code generation.",
    )

    generation_summary: str = Field(
        min_length=1,
        description="Summary of the generated application files.",
    )
