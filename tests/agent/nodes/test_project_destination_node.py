import pytest

from src.agent.nodes.project_destination_node import (
    project_destination_node,
)


def test_project_destination_node_approves_valid_destination(tmp_path):
    """Should approve a valid project destination."""

    result = project_destination_node(
        {
            "project_parent_directory": str(tmp_path),
            "project_name": "employee-management",
        }
    )

    expected_path = tmp_path / "employee-management"

    assert result["project_parent_directory"] == str(tmp_path.resolve())
    assert result["project_path"] == str(expected_path)
    assert result["project_destination_status"] == "valid"
    assert result["project_destination_approved"] is True
    assert result["project_destination_errors"] == []

    # Validation must not create the project directory.
    assert not expected_path.exists()


def test_project_destination_node_rejects_missing_parent_directory():
    """Should reject an empty parent directory."""

    result = project_destination_node(
        {
            "project_parent_directory": "",
            "project_name": "employee-management",
        }
    )

    assert result["project_destination_status"] == "invalid"
    assert result["project_destination_approved"] is False
    assert result["project_path"] == ""
    assert result["project_destination_errors"]


def test_project_destination_node_rejects_nonexistent_parent_directory(
    tmp_path,
):
    """Should reject a parent directory that does not exist."""

    parent_directory = tmp_path / "nonexistent"

    result = project_destination_node(
        {
            "project_parent_directory": str(parent_directory),
            "project_name": "employee-management",
        }
    )

    assert result["project_destination_status"] == "invalid"
    assert result["project_destination_approved"] is False
    assert result["project_destination_errors"]


def test_project_destination_node_rejects_existing_project_directory(
    tmp_path,
):
    """Should reject an existing project directory."""

    project_directory = tmp_path / "employee-management"
    project_directory.mkdir()

    result = project_destination_node(
        {
            "project_parent_directory": str(tmp_path),
            "project_name": "employee-management",
        }
    )

    assert result["project_destination_status"] == "already_exists"
    assert result["project_destination_approved"] is False
    assert result["project_path"] == str(project_directory)
    assert result["project_destination_errors"]


def test_project_destination_node_rejects_invalid_project_name(tmp_path):
    """Should reject an unsafe project name."""

    result = project_destination_node(
        {
            "project_parent_directory": str(tmp_path),
            "project_name": "../outside",
        }
    )

    assert result["project_destination_status"] == "invalid"
    assert result["project_destination_approved"] is False
    assert result["project_destination_errors"]


def test_project_destination_node_rejects_missing_project_name(tmp_path):
    """Should reject an empty project name."""

    result = project_destination_node(
        {
            "project_parent_directory": str(tmp_path),
            "project_name": "",
        }
    )

    assert result["project_destination_status"] == "invalid"
    assert result["project_destination_approved"] is False
    assert result["project_destination_errors"]