from unittest.mock import MagicMock

from src.agent.nodes import architect_node as architect_node_module
from src.models.architecture_output import (
    ArchitectureComponent,
    ArchitectureOutput,
)


def create_architecture_output() -> ArchitectureOutput:
    return ArchitectureOutput(
        architecture_style="Layered Architecture",
        architecture_overview="Employee management REST API.",
        components=[
            ArchitectureComponent(
                name="EmployeeService",
                package_name="com.example.employee.service",
                responsibility="Employee business logic.",
            )
        ],
        package_structure=[
            "com.example.employee.controller",
            "com.example.employee.service",
            "com.example.employee.repository",
        ],
        api_design=[],
        data_models=[],
        dependencies=["spring-boot-starter-web"],
        security_design=["Validate incoming requests."],
        exception_handling=["Global exception handler."],
        testing_strategy=["JUnit 5", "Mockito"],
        design_decisions=[
            "Use layered architecture for separation of concerns."
        ],
    )


def test_architect_node_generates_architecture(monkeypatch):
    expected_architecture = create_architecture_output()

    mock_generate_architecture = MagicMock(
        return_value=expected_architecture
    )

    monkeypatch.setattr(
        architect_node_module,
        "generate_architecture",
        mock_generate_architecture,
    )

    state = {
        "user_request": "Build employee management API",
        "project_name": "employee-management",
        "project_overview": "Employee management REST API",
        "language": "java",
        "framework": "spring-boot",
        "build_tool": "maven",
        "requirements": {
            "functional_requirements": [
                "Create employees"
            ],
            "non_functional_requirements": [
                "Security"
            ],
        },
        "implementation_plan": [
            {
                "task_id": 1,
                "title": "Create Spring Boot project",
                "description": "Initialize application.",
                "dependencies": [],
                "acceptance_criteria": [
                    "Application starts successfully."
                ],
            }
        ],
        "planner_approved": True,
    }

    result = architect_node_module.architect_node(state)

    assert result["workflow_status"] == "architecture_completed"
    assert result["architecture"] == expected_architecture.model_dump()

    mock_generate_architecture.assert_called_once_with(
        {
            "user_request": "Build employee management API",
            "project_name": "employee-management",
            "project_overview": "Employee management REST API",
            "language": "java",
            "framework": "spring-boot",
            "build_tool": "maven",
            "requirements": state["requirements"],
            "implementation_plan": state["implementation_plan"],
        }
    )


def test_architect_node_handles_optional_framework_values(monkeypatch):
    expected_architecture = create_architecture_output()

    mock_generate_architecture = MagicMock(
        return_value=expected_architecture
    )

    monkeypatch.setattr(
        architect_node_module,
        "generate_architecture",
        mock_generate_architecture,
    )

    state = {
        "user_request": "Build an application",
        "project_name": "sample-app",
        "project_overview": "Sample application",
        "language": "python",
    }

    result = architect_node_module.architect_node(state)

    architect_data = mock_generate_architecture.call_args.args[0]

    assert architect_data["framework"] is None
    assert architect_data["build_tool"] is None
    assert architect_data["requirements"] == {}
    assert architect_data["implementation_plan"] == []
    assert result["architecture"] == expected_architecture.model_dump()