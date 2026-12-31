from unittest.mock import MagicMock

from src.models.architecture_output import (
    ArchitectureComponent,
    ArchitectureOutput,
)
from src.services import architect_service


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


def test_get_architect_chain(monkeypatch):
    mock_llm = MagicMock()
    mock_structured_llm = MagicMock()

    mock_llm.with_structured_output.return_value = (
        mock_structured_llm
    )

    monkeypatch.setattr(
        architect_service,
        "get_llm",
        lambda: mock_llm,
    )

    chain = architect_service.get_architect_chain()

    assert chain is not None

    mock_llm.with_structured_output.assert_called_once_with(
        ArchitectureOutput
    )


def test_generate_architecture(monkeypatch):
    expected_result = create_architecture_output()

    mock_chain = MagicMock()
    mock_chain.invoke.return_value = expected_result

    monkeypatch.setattr(
        architect_service,
        "get_architect_chain",
        lambda: mock_chain,
    )

    architect_data = {
        "user_request": "Build employee management API",
        "project_name": "employee-management",
        "project_overview": "Employee management REST API.",
        "language": "java",
        "framework": "spring-boot",
        "build_tool": "maven",
        "requirements": {
            "functional_requirements": [
                "Create employees"
            ]
        },
        "implementation_plan": [],
    }

    result = architect_service.generate_architecture(
        architect_data
    )

    assert result == expected_result

    mock_chain.invoke.assert_called_once_with(
        architect_data
    )