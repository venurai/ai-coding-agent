from src.services.project_destination_service import (
    validate_project_destination,
)


def project_destination_node(state: dict) -> dict:
    parent_directory = state.get("project_parent_directory", "")
    project_name = state.get("project_name", "")

    destination = validate_project_destination(
        parent_directory=parent_directory,
        project_name=project_name,
    )

    return {
        "project_parent_directory": destination.parent_directory,
        "project_path": destination.project_path or "",
        "project_destination_status": destination.destination_status,
        "project_destination_errors": destination.destination_errors,
        "project_destination_approved": destination.destination_approved,
    }