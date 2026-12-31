from unittest.mock import patch

from src.agent.nodes.code_generation_validation_node import (
    code_generation_validation_node,
)


def valid_state():
    return {
        "user_request": "Create an employee management API",
        "architecture": {
            "style": "layered",
            "package_structure": [
                "com.example.employee",
                "com.example.employee.entity",
            ],
        },
        "generation_status": "completed",
        "generated_files": [
            {
                "file_path": "pom.xml",
                "file_name": "pom.xml",
                "file_type": "xml",
                "content": "<project></project>",
                "description": "Maven configuration",
            },
            {
                "file_path": (
                    "src/main/java/com/example/employee/"
                    "entity/Employee.java"
                ),
                "file_name": "Employee.java",
                "file_type": "java",
                "content": (
                    "package com.example.employee.entity;\n"
                    "public class Employee {}"
                ),
                "description": "Employee entity",
            },
        ],
    }


@patch(
    "src.agent.nodes.code_generation_validation_node.validate_generated_code"
)
def test_validation_node_approves_valid_generated_code(
    mock_validate,
):
    mock_validate.return_value = []

    result = code_generation_validation_node(valid_state())

    assert result["code_generation_approved"] is True
    assert result["code_generation_validation_status"] == "passed"
    assert result["code_generation_validation_errors"] == []
    assert result["workflow_status"] == "code_generation_approved"


@patch(
    "src.agent.nodes.code_generation_validation_node.validate_generated_code"
)
def test_validation_node_rejects_invalid_generated_code(
    mock_validate,
):
    mock_validate.return_value = [
        "Duplicate file path 'pom.xml'."
    ]

    result = code_generation_validation_node(valid_state())

    assert result["code_generation_approved"] is False
    assert result["code_generation_validation_status"] == "failed"
    assert len(result["code_generation_validation_errors"]) == 1
    assert result["workflow_status"] == (
        "code_generation_validation_failed"
    )


@patch(
    "src.agent.nodes.code_generation_validation_node.validate_generated_code"
)
def test_validation_node_passes_correct_inputs_to_service(
    mock_validate,
):
    state = valid_state()
    mock_validate.return_value = []

    code_generation_validation_node(state)

    mock_validate.assert_called_once_with(
        generated_files=state["generated_files"],
        architecture=state["architecture"],
        generation_status=state["generation_status"],
    )


@patch(
    "src.agent.nodes.code_generation_validation_node.validate_generated_code"
)
def test_validation_node_rejects_missing_generation_status(
    mock_validate,
):
    state = valid_state()
    state.pop("generation_status")

    mock_validate.return_value = ["Generation status must be completed."]

    result = code_generation_validation_node(state)

    assert result["code_generation_approved"] is False


@patch(
    "src.agent.nodes.code_generation_validation_node.validate_generated_code"
)
def test_validation_node_rejects_when_generated_files_are_missing(
    mock_validate,
):
    state = valid_state()
    state.pop("generated_files")

    mock_validate.return_value = ["No generated files were provided."]

    result = code_generation_validation_node(state)

    assert result["code_generation_approved"] is False
    assert result["code_generation_validation_errors"] == [
        "No generated files were provided."
    ]