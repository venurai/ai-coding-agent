
from src.models.file_writer_output import (
    FileWriteResult,
    FileWriterOutput,
)
from src.services.file_writer_validation_service import (
    FileWriterValidationService,
)
from src.services.filesystem_service import FilesystemService


class FileWriterService:
    """Coordinates validation and writing of generated project files."""

    def __init__(
        self,
        filesystem_service: FilesystemService | None = None,
        validation_service: FileWriterValidationService | None = None,
    ):
        self.filesystem_service = (
            filesystem_service or FilesystemService()
        )

        self.validation_service = (
            validation_service or FileWriterValidationService()
        )

    def write_project_files(
        self,
        project_path: str,
        generated_files: list[dict],
        destination_approved: bool,
    ) -> FileWriterOutput:

        if not destination_approved:
            raise ValueError(
                "Project destination has not been approved."
            )

        validation = self.validation_service.validate_generated_files(
            generated_files
        )

        if not validation.validation_approved:
            return FileWriterOutput(
                project_path=str(project_path),
                write_status="failed",
                total_files=(
                    len(generated_files)
                    if isinstance(generated_files, list)
                    else 0
                ),
                failed_files=(
                    len(generated_files)
                    if isinstance(generated_files, list)
                    else 0
                ),
                write_errors=validation.validation_errors,
            )

        results: list[FileWriteResult] = []
        errors: list[str] = []

        try:
            project_directory = (
                self.filesystem_service.create_project_directory(
                    project_path
                )
            )

        except (OSError, ValueError) as exc:
            return FileWriterOutput(
                project_path=str(project_path),
                write_status="failed",
                total_files=len(generated_files),
                failed_files=len(generated_files),
                file_results=[
                    FileWriteResult(
                        file_path=item["file_path"],
                        status="failed",
                        error=f"Project directory creation failed: {exc}",
                    )
                    for item in generated_files
                ],
                write_errors=[
                    f"Project directory creation failed: {exc}"
                ],
            )

        for item in generated_files:
            relative_path = item["file_path"]

            try:
                self.filesystem_service.write_file(
                    project_directory=project_directory,
                    relative_path=relative_path,
                    content=item["content"],
                )

                results.append(
                    FileWriteResult(
                        file_path=relative_path,
                        status="written",
                    )
                )

            except (OSError, ValueError, TypeError) as exc:
                results.append(
                    FileWriteResult(
                        file_path=relative_path,
                        status="failed",
                        error=str(exc),
                    )
                )

                errors.append(
                    f"Failed to write '{relative_path}': {exc}"
                )

        successful_files = sum(
            result.status == "written"
            for result in results
        )

        failed_files = sum(
            result.status == "failed"
            for result in results
        )

        if failed_files == 0:
            write_status = "completed"
        elif successful_files > 0:
            write_status = "partial"
        else:
            write_status = "failed"

        return FileWriterOutput(
            project_path=str(project_directory),
            write_status=write_status,
            total_files=len(generated_files),
            successful_files=successful_files,
            failed_files=failed_files,
            file_results=results,
            write_errors=errors,
        )
