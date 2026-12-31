
from typing import Any

from src.agent.state import CodingAgentState
from src.services.file_writer_service import FileWriterService
from src.services.file_writer_validation_service import (
    FileWriterValidationService,
)
from src.services.filesystem_service import FilesystemService


def file_writer_node(
    state: CodingAgentState,
) -> dict[str, Any]:

    # --------------------------------
    # 1. Read required state
    # --------------------------------

    generated_files = state.get("generated_files", [])
    project_path = state.get("project_path")

    code_generation_approved = state.get(
        "code_generation_approved",
        False,
    )

    project_destination_approved = state.get(
        "project_destination_approved",
        False,
    )

    project_destination_status = state.get(
        "project_destination_status",
    )

    # --------------------------------
    # 2. Validate workflow prerequisites
    # --------------------------------

    validation_errors: list[str] = []

    if not code_generation_approved:
        validation_errors.append(
            "Code generation has not been approved."
        )

    if not project_destination_approved:
        validation_errors.append(
            "Project destination has not been approved."
        )

    if project_destination_status != "valid":
        validation_errors.append(
            "Project destination validation is not successful."
        )

    if not project_path:
        validation_errors.append(
            "Project destination path is missing."
        )

    if validation_errors:
        return {
            "file_write_status": "failed",
            "file_write_errors": validation_errors,
            "file_write_results": [],
            "file_write_summary": (
                "File writing was rejected because "
                "workflow prerequisites were not satisfied."
            ),
        }

    # --------------------------------
    # 3. Initialize services
    # --------------------------------

    filesystem_service = FilesystemService()

    validation_service = FileWriterValidationService()

    file_writer_service = FileWriterService(
        filesystem_service=filesystem_service,
        validation_service=validation_service,
    )

    # --------------------------------
    # 4. Write generated project files
    # --------------------------------

    write_result = file_writer_service.write_project_files(
        project_path=project_path,
        generated_files=generated_files,
        destination_approved=project_destination_approved,
    )

    # --------------------------------
    # 5. Prepare file-writing summary
    # --------------------------------

    summary = (
        f"File writing {write_result.write_status}. "
        f"Total files: {write_result.total_files}. "
        f"Successfully written: {write_result.successful_files}. "
        f"Failed: {write_result.failed_files}."
    )

    # --------------------------------
    # 6. Return updated LangGraph state
    # --------------------------------

    return {
        "file_write_status": write_result.write_status,
        "file_write_errors": write_result.write_errors,
        "file_write_results": [
            file_result.model_dump()
            for file_result in write_result.file_results
        ],
        "file_write_summary": summary,
    }
