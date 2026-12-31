
from pathlib import Path

import pytest

from src.services.project_destination_service import (
    validate_project_destination,
)


def test_valid_project_destination(tmp_path):
    result = validate_project_destination(
        parent_directory=str(tmp_path),
        project_name="employee-management",
    )

    assert result.destination_approved is True
    assert result.destination_status == "valid"
    assert result.project_name == "employee-management"
    assert result.project_path == str(
        tmp_path / "employee-management"
    )
    assert result.destination_errors == []


def test_empty_parent_directory():
    result = validate_project_destination(
        parent_directory="",
        project_name="employee-management",
    )

    assert result.destination_approved is False
    assert result.destination_status == "invalid"
    assert "Parent directory cannot be empty." in result.destination_errors


def test_empty_project_name(tmp_path):
    result = validate_project_destination(
        parent_directory=str(tmp_path),
        project_name="",
    )

    assert result.destination_approved is False
    assert result.destination_status == "invalid"
    assert "Project name cannot be empty." in result.destination_errors


def test_parent_directory_does_not_exist(tmp_path):
    missing_parent = tmp_path / "missing"

    result = validate_project_destination(
        parent_directory=str(missing_parent),
        project_name="employee-management",
    )

    assert result.destination_approved is False
    assert result.destination_status == "invalid"
    assert "Parent directory does not exist." in result.destination_errors


def test_parent_path_is_a_file(tmp_path):
    parent_file = tmp_path / "parent.txt"
    parent_file.write_text("test")

    result = validate_project_destination(
        parent_directory=str(parent_file),
        project_name="employee-management",
    )

    assert result.destination_approved is False
    assert result.destination_status == "invalid"
    assert "Parent path is not a directory." in result.destination_errors


def test_project_directory_already_exists(tmp_path):
    existing_project = tmp_path / "employee-management"
    existing_project.mkdir()

    result = validate_project_destination(
        parent_directory=str(tmp_path),
        project_name="employee-management",
    )

    assert result.destination_approved is False
    assert result.destination_status == "already_exists"
    assert "Project destination already exists. Choose another project name or parent directory." in result.destination_errors[0]


def test_project_file_already_exists(tmp_path):
    existing_project = tmp_path / "employee-management"
    existing_project.write_text("existing content")

    result = validate_project_destination(
        parent_directory=str(tmp_path),
        project_name="employee-management",
    )

    assert result.destination_approved is False
    assert result.destination_status == "already_exists"


@pytest.mark.parametrize(
    "project_name",
    [
        "../outside",
        "..",
        ".",
        "employee/management",
        "employee\\management",
        "employee:management",
        "employee*management",
        "CON",
        "NUL",
        "COM1",
        "LPT1",
        "employee-management.",
    ],
)
def test_invalid_project_names(tmp_path, project_name):
    result = validate_project_destination(
        parent_directory=str(tmp_path),
        project_name=project_name,
    )

    assert result.destination_approved is False
    assert result.destination_status == "invalid"
    assert result.destination_errors


def test_existing_parent_directory_is_not_modified(tmp_path):
    existing_file = tmp_path / "important.txt"
    existing_file.write_text("do not modify")

    result = validate_project_destination(
        parent_directory=str(tmp_path),
        project_name="employee-management",
    )

    assert result.destination_approved is True
    assert existing_file.read_text() == "do not modify"

    # Validation must not create the project directory.
    assert not (tmp_path / "employee-management").exists()


def test_project_name_with_valid_hyphen_and_underscore(tmp_path):
    result = validate_project_destination(
        parent_directory=str(tmp_path),
        project_name="employee_management-api",
    )

    assert result.destination_approved is True
    assert result.destination_status == "valid"


def test_whitespace_around_project_name_is_trimmed(tmp_path):
    result = validate_project_destination(
        parent_directory=str(tmp_path),
        project_name="  employee-management  ",
    )

    assert result.destination_approved is True
    assert result.project_name == "employee-management"
