import pytest

from src.services.planner_validation_service import (
    validate_planner_output,
)


@pytest.fixture
def valid_planner_data():
    return {
        "project_name": "employee-management",
        "project_overview": "Employee management REST API",
        "language": "java",
        "implementation_plan": [
            {
                "task_id": 1,
                "title": "Create Maven project",
                "description": "Initialize Spring Boot project",
                "dependencies": [],
                "acceptance_criteria": [
                    "Project builds successfully"
                ],
            },
            {
                "task_id": 2,
                "title": "Create Employee entity",
                "description": "Implement employee data model",
                "dependencies": [1],
                "acceptance_criteria": [
                    "Employee entity is created"
                ],
            },
        ],
    }


def test_valid_planner_output(valid_planner_data):
    errors = validate_planner_output(valid_planner_data)

    assert errors == []


def test_missing_project_name(valid_planner_data):
    valid_planner_data["project_name"] = ""

    errors = validate_planner_output(valid_planner_data)

    assert "Project name cannot be empty." in errors


def test_missing_project_overview(valid_planner_data):
    valid_planner_data["project_overview"] = ""

    errors = validate_planner_output(valid_planner_data)

    assert "Project overview cannot be empty." in errors


def test_duplicate_task_ids(valid_planner_data):
    valid_planner_data["implementation_plan"][1]["task_id"] = 1

    errors = validate_planner_output(valid_planner_data)

    assert "Duplicate task ID: 1." in errors


def test_invalid_task_id(valid_planner_data):
    valid_planner_data["implementation_plan"][0]["task_id"] = 0

    errors = validate_planner_output(valid_planner_data)

    assert any("Invalid task ID" in error for error in errors)


def test_missing_task_description(valid_planner_data):
    valid_planner_data["implementation_plan"][0]["description"] = ""

    errors = validate_planner_output(valid_planner_data)

    assert "Task 1 has an empty description." in errors


def test_missing_acceptance_criteria(valid_planner_data):
    valid_planner_data["implementation_plan"][0][
        "acceptance_criteria"
    ] = []

    errors = validate_planner_output(valid_planner_data)

    assert "Task 1 must contain acceptance criteria." in errors


def test_nonexistent_dependency(valid_planner_data):
    valid_planner_data["implementation_plan"][1][
        "dependencies"
    ] = [99]

    errors = validate_planner_output(valid_planner_data)

    assert any(
        "depends on nonexistent task 99" in error
        for error in errors
    )


def test_dependency_must_appear_earlier(valid_planner_data):
    valid_planner_data["implementation_plan"][0][
        "dependencies"
    ] = [2]

    errors = validate_planner_output(valid_planner_data)

    assert any(
        "must appear earlier" in error
        for error in errors
    )


def test_empty_implementation_plan(valid_planner_data):
    valid_planner_data["implementation_plan"] = []

    errors = validate_planner_output(valid_planner_data)

    assert (
        "Implementation plan must contain at least one task."
        in errors
    )