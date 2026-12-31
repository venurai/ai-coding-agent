
import pytest

from src.models.file_writer_output import FileWriterOutput
from src.services.file_writer_service import FileWriterService
from src.services.file_writer_validation_service import (
    FileWriterValidationService,
)
from src.services.filesystem_service import FilesystemService


@pytest.fixture
def file_writer_service():
    filesystem_service = FilesystemService()
    validation_service = FileWriterValidationService()

    return FileWriterService(
        filesystem_service=filesystem_service,
        validation_service=validation_service,
    )


def test_write_project_files_success(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"

    generated_files = [
        {
            "file_path": "README.md",
            "content": "# Employee Management",
        },
        {
            "file_path": "src/main/java/Employee.java",
            "content": "public class Employee {}",
        },
    ]

    result = file_writer_service.write_project_files(
        project_path=str(project_path),
        generated_files=generated_files,
        destination_approved=True,
    )

    assert isinstance(result, FileWriterOutput)
    assert result.write_status == "completed"
    assert result.total_files == 2
    assert result.successful_files == 2
    assert result.failed_files == 0

    assert (project_path / "README.md").read_text() == (
        "# Employee Management"
    )

    assert (
        project_path / "src/main/java/Employee.java"
    ).read_text() == "public class Employee {}"


def test_write_project_files_rejects_unapproved_destination(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"

    generated_files = [
        {
            "file_path": "README.md",
            "content": "# Project",
        },
    ]

    with pytest.raises(ValueError):
        file_writer_service.write_project_files(
            project_path=str(project_path),
            generated_files=generated_files,
            destination_approved=False,
        )

    assert not project_path.exists()


def test_write_project_files_rejects_empty_files(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"

    result = file_writer_service.write_project_files(
        project_path=str(project_path),
        generated_files=[],
        destination_approved=True,
    )

    assert result.write_status == "failed"
    assert result.total_files == 0
    assert result.successful_files == 0
    assert result.failed_files == 0
    assert result.write_errors

    assert not project_path.exists()


def test_write_project_files_rejects_existing_project(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"
    project_path.mkdir()

    existing_file = project_path / "existing.txt"
    existing_file.write_text("Existing content")

    generated_files = [
        {
            "file_path": "README.md",
            "content": "# Project",
        },
    ]

    result = file_writer_service.write_project_files(
        project_path=str(project_path),
        generated_files=generated_files,
        destination_approved=True,
    )

    assert result.write_status == "failed"
    assert result.successful_files == 0
    assert result.failed_files == 1

    assert existing_file.read_text() == "Existing content"
    assert not (project_path / "README.md").exists()


def test_write_project_files_rejects_collection_with_unsafe_path(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"

    generated_files = [
        {
            "file_path": "README.md",
            "content": "# Project",
        },
        {
            "file_path": "../outside.txt",
            "content": "Unsafe content",
        },
        {
            "file_path": "src/main/java/Employee.java",
            "content": "public class Employee {}",
        },
    ]

    result = file_writer_service.write_project_files(
        project_path=str(project_path),
        generated_files=generated_files,
        destination_approved=True,
    )

    assert result.write_status == "failed"
    assert result.total_files == 3
    assert result.successful_files == 0
    assert result.failed_files == 3
    assert result.write_errors

    # The complete collection must be rejected before writing.
    assert not project_path.exists()
    assert not (tmp_path / "outside.txt").exists()


def test_write_project_files_reports_all_file_failures(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"

    generated_files = [
        {
            "file_path": "../outside1.txt",
            "content": "Unsafe content 1",
        },
        {
            "file_path": "../outside2.txt",
            "content": "Unsafe content 2",
        },
    ]

    result = file_writer_service.write_project_files(
        project_path=str(project_path),
        generated_files=generated_files,
        destination_approved=True,
    )

    assert result.write_status == "failed"
    assert result.total_files == 2
    assert result.successful_files == 0
    assert result.failed_files == 2
    assert result.write_errors

    assert not project_path.exists()
    assert not (tmp_path / "outside1.txt").exists()
    assert not (tmp_path / "outside2.txt").exists()


def test_write_project_files_does_not_overwrite_existing_file(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"
    project_path.mkdir()

    existing_file = project_path / "README.md"
    existing_file.write_text("Original content")

    generated_files = [
        {
            "file_path": "README.md",
            "content": "New content",
        },
    ]

    result = file_writer_service.write_project_files(
        project_path=str(project_path),
        generated_files=generated_files,
        destination_approved=True,
    )

    assert result.write_status == "failed"
    assert result.successful_files == 0

    # Existing content must remain untouched.
    assert existing_file.read_text() == "Original content"


def test_write_project_files_reports_invalid_file_item(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"

    generated_files = [
        {
            "file_path": "README.md",
            "content": "# Project",
        },
        None,
    ]

    result = file_writer_service.write_project_files(
        project_path=str(project_path),
        generated_files=generated_files,
        destination_approved=True,
    )

    assert result.write_status == "failed"
    assert result.total_files == 2
    assert result.successful_files == 0
    assert result.failed_files == 2
    assert result.write_errors

    # Invalid collection must not create the project directory.
    assert not project_path.exists()


def test_invalid_collection_does_not_create_project_directory(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"

    generated_files = [
        {
            "file_path": "README.md",
            "content": "# Project",
        },
        {
            "file_path": "src/main/java/Employee.java",
            "content": None,
        },
    ]

    result = file_writer_service.write_project_files(
        project_path=str(project_path),
        generated_files=generated_files,
        destination_approved=True,
    )

    assert result.write_status == "failed"
    assert result.successful_files == 0
    assert result.write_errors

    assert not project_path.exists()


def test_duplicate_file_paths_do_not_create_project_directory(
    tmp_path,
    file_writer_service,
):
    project_path = tmp_path / "employee-management"

    generated_files = [
        {
            "file_path": "README.md",
            "content": "# Project",
        },
        {
            "file_path": "README.md",
            "content": "# Duplicate",
        },
    ]

    result = file_writer_service.write_project_files(
        project_path=str(project_path),
        generated_files=generated_files,
        destination_approved=True,
    )

    assert result.write_status == "failed"
    assert result.successful_files == 0
    assert result.failed_files == 2
    assert result.write_errors

    assert not project_path.exists()
