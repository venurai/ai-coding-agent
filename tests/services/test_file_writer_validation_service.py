
import pytest

from src.services.file_writer_validation_service import (
    FileWriterValidationService,
)


@pytest.fixture
def validation_service():
    return FileWriterValidationService()


def test_valid_generated_files(validation_service):
    generated_files = [
        {
            "file_path": "pom.xml",
            "content": "<project></project>",
        },
        {
            "file_path": "README.md",
            "content": "# Project",
        },
        {
            "file_path": "src/main/java/Employee.java",
            "content": "public class Employee {}",
        },
    ]

    result = validation_service.validate_generated_files(
        generated_files
    )

    assert result.validation_status == "valid"
    assert result.validation_approved is True
    assert result.validated_file_count == 3
    assert result.validation_errors == []


def test_reject_empty_generated_files(validation_service):
    result = validation_service.validate_generated_files([])

    assert result.validation_status == "invalid"
    assert result.validation_approved is False
    assert result.validation_errors


def test_reject_non_list_generated_files(validation_service):
    result = validation_service.validate_generated_files(None)

    assert result.validation_status == "invalid"
    assert result.validation_approved is False


def test_reject_invalid_file_item(validation_service):
    generated_files = [
        {
            "file_path": "README.md",
            "content": "# Project",
        },
        None,
    ]

    result = validation_service.validate_generated_files(
        generated_files
    )

    assert result.validation_status == "invalid"
    assert result.validation_approved is False


@pytest.mark.parametrize(
    "file_path",
    [
        "",
        "../outside.txt",
        "../../outside.txt",
        "/tmp/outside.txt",
        r"C:\outside.txt",
        r"..\outside.txt",
    ],
)
def test_reject_unsafe_file_paths(
    validation_service,
    file_path,
):
    generated_files = [
        {
            "file_path": file_path,
            "content": "Test",
        }
    ]

    result = validation_service.validate_generated_files(
        generated_files
    )

    assert result.validation_status == "invalid"
    assert result.validation_approved is False


def test_reject_non_string_file_content(validation_service):
    generated_files = [
        {
            "file_path": "README.md",
            "content": 123,
        }
    ]

    result = validation_service.validate_generated_files(
        generated_files
    )

    assert result.validation_status == "invalid"
    assert result.validation_approved is False


def test_reject_duplicate_file_paths(validation_service):
    generated_files = [
        {
            "file_path": "README.md",
            "content": "# First",
        },
        {
            "file_path": "README.md",
            "content": "# Second",
        },
    ]

    result = validation_service.validate_generated_files(
        generated_files
    )

    assert result.validation_status == "invalid"
    assert result.validation_approved is False


def test_reject_case_insensitive_duplicate_paths(validation_service):
    generated_files = [
        {
            "file_path": "README.md",
            "content": "# First",
        },
        {
            "file_path": "readme.md",
            "content": "# Second",
        },
    ]

    result = validation_service.validate_generated_files(
        generated_files
    )

    assert result.validation_status == "invalid"
    assert result.validation_approved is False


def test_reject_missing_file_path(validation_service):
    generated_files = [
        {
            "content": "# Project",
        }
    ]

    result = validation_service.validate_generated_files(
        generated_files
    )

    assert result.validation_status == "invalid"
    assert result.validation_approved is False
