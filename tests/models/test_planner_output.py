import pytest
from pydantic import ValidationError

from src.models.planner_output import (
    ImplementationTask,
    PlannerOutput,
)


def valid_planner_data():
    return {
        "project_name": "employee-management",
        "project_overview": "Employee management REST API",
        "language": "java",
        "framework": "spring-boot",
        "build_tool": "maven",
        "functional_requirements": [
            "Create employee",
            "Update employee",
        ],
        "non_functional_requirements": [
            "Secure REST APIs",
        ],
        "business_rules": [
            "Employee email must be unique",
        ],
        "assumptions": [],
        "open_questions": [],
        "implementation_plan": [
            {
                "task_id": 1,
                "title": "Create Spring Boot project",
                "description": "Set up Maven project",
                "dependencies": [],
                "acceptance_criteria": [
                    "Project builds successfully"
                ],
            }
        ],
    }


def test_planner_output_accepts_valid_data():

    result = PlannerOutput.model_validate(
        valid_planner_data()
    )

    assert result.project_name == "employee-management"
    assert result.language == "java"
    assert len(result.implementation_plan) == 1


def test_implementation_task_rejects_invalid_task_id():

    with pytest.raises(ValidationError):

        ImplementationTask(
            task_id=0,
            title="Create project",
            description="Create Maven project",
            dependencies=[],
            acceptance_criteria=["Project builds"],
        )


def test_planner_output_rejects_missing_project_name():

    data = valid_planner_data()
    del data["project_name"]

    with pytest.raises(ValidationError):
        PlannerOutput.model_validate(data)


def test_planner_output_model_dump():

    result = PlannerOutput.model_validate(
        valid_planner_data()
    )

    data = result.model_dump()

    assert isinstance(data, dict)
    assert data["project_name"] == "employee-management"
    assert data["implementation_plan"][0]["task_id"] == 1