
import os
import re
from pathlib import Path

from src.models.project_destination_output import (
    ProjectDestinationOutput,
)


# Reject names that could create unsafe or ambiguous paths.
INVALID_PROJECT_NAME_PATTERN = re.compile(r'[<>:"/\\|?*\x00-\x1f]')

WINDOWS_RESERVED_NAMES = {
    "CON",
    "PRN",
    "AUX",
    "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}


def validate_project_destination(
    parent_directory: str,
    project_name: str,
) -> ProjectDestinationOutput:

    errors: list[str] = []

    if not parent_directory or not parent_directory.strip():
        errors.append("Parent directory cannot be empty.")

    if not project_name or not project_name.strip():
        errors.append("Project name cannot be empty.")

    if errors:
        return ProjectDestinationOutput(
            parent_directory=parent_directory or "",
            project_name=project_name or "",
            destination_status="invalid",
            destination_errors=errors,
        )

    project_name = project_name.strip()

    if project_name in {".", ".."}:
        errors.append("Project name cannot be '.' or '..'.")

    if INVALID_PROJECT_NAME_PATTERN.search(project_name):
        errors.append("Project name contains invalid characters.")

    if project_name.endswith((" ", ".")):
        errors.append("Project name cannot end with a space or period.")

    if project_name.upper().split(".")[0] in WINDOWS_RESERVED_NAMES:
        errors.append("Project name is a reserved Windows name.")

    if errors:
        return ProjectDestinationOutput(
            parent_directory=parent_directory,
            project_name=project_name,
            destination_status="invalid",
            destination_errors=errors,
        )

    try:
        parent_path = Path(parent_directory).expanduser()

        if not parent_path.exists():
            errors.append("Parent directory does not exist.")

        elif not parent_path.is_dir():
            errors.append("Parent path is not a directory.")

        elif not os.access(parent_path, os.R_OK | os.W_OK | os.X_OK):
            errors.append("Parent directory is not accessible.")

        if errors:
            return ProjectDestinationOutput(
                parent_directory=str(parent_path),
                project_name=project_name,
                destination_status="invalid",
                destination_errors=errors,
            )

        parent_path = parent_path.resolve(strict=True)
        project_path = parent_path / project_name

        # Reject an existing file or directory.
        if project_path.exists() or project_path.is_symlink():
            return ProjectDestinationOutput(
                parent_directory=str(parent_path),
                project_name=project_name,
                project_path=str(project_path),
                destination_status="already_exists",
                destination_errors=[
                    "Project destination already exists. "
                    "Choose another project name or parent directory."
                ],
            )

        return ProjectDestinationOutput(
            parent_directory=str(parent_path),
            project_name=project_name,
            project_path=str(project_path),
            destination_status="valid",
            destination_errors=[],
            destination_approved=True,
        )

    except (OSError, RuntimeError, ValueError) as exc:
        return ProjectDestinationOutput(
            parent_directory=parent_directory,
            project_name=project_name,
            destination_status="invalid",
            destination_errors=[
                f"Unable to validate project destination: {exc}"
            ],
        )
