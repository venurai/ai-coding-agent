
from pathlib import PurePosixPath, PureWindowsPath

from src.models.file_writer_validation_output import (
    FileWriterValidationOutput,
)


class FileWriterValidationService:
    """Validates generated file artifacts before filesystem writes."""

    def validate_generated_files(
        self,
        generated_files: list[dict],
    ) -> FileWriterValidationOutput:

        errors: list[str] = []

        if not isinstance(generated_files, list):
            return FileWriterValidationOutput(
                validation_status="invalid",
                validation_errors=[
                    "Generated files must be provided as a list."
                ],
            )

        if not generated_files:
            return FileWriterValidationOutput(
                validation_status="invalid",
                validation_errors=[
                    "Generated files cannot be empty."
                ],
            )

        seen_paths: set[str] = set()

        for index, item in enumerate(generated_files):

            if not isinstance(item, dict):
                errors.append(
                    f"Generated file at index {index} must be a dictionary."
                )
                continue

            file_path = item.get("file_path")
            content = item.get("content")

            if not isinstance(file_path, str):
                errors.append(
                    f"Generated file at index {index} must have a string file_path."
                )
                continue

            if not file_path.strip():
                errors.append(
                    f"Generated file at index {index} has an empty file_path."
                )
                continue

            if not isinstance(content, str):
                errors.append(
                    f"Generated file '{file_path}' must have string content."
                )

            posix_path = PurePosixPath(file_path)
            windows_path = PureWindowsPath(file_path)

            if (
                posix_path.is_absolute()
                or windows_path.is_absolute()
                or windows_path.drive
                or ".." in posix_path.parts
                or ".." in windows_path.parts
            ):
                errors.append(
                    f"Unsafe file path detected: '{file_path}'."
                )
                continue

            if file_path in {".", ".."}:
                errors.append(
                    f"Invalid file path: '{file_path}'."
                )
                continue

            normalized_path = posix_path.as_posix().casefold()

            if normalized_path in seen_paths:
                errors.append(
                    f"Duplicate file path detected: '{file_path}'."
                )
                continue

            seen_paths.add(normalized_path)

        return FileWriterValidationOutput(
            validation_status="invalid" if errors else "valid",
            validation_errors=errors,
            validated_file_count=(
                len(generated_files) if not errors else 0
            ),
            validation_approved=not errors,
        )
