from unittest.mock import patch

from src.agent.nodes.code_generator_node import (
    code_generator_node,
)
from src.models.code_generator_output import (
    CodeGeneratorOutput,
    GeneratedFile,
)


def valid_state():
    return {
        "user_request": "Create an employee management API",
        "project_name": "employee-management",
        "project_overview": "Employee management REST API",
        "language": "Java",
        "framework": "Spring Boot",
        "build_tool": "Maven",
        "requirements": {
            "functional": ["Create employee", "Get employee"],
        },
        "implementation_plan": [
            {
                "task_id": 1,
                "description": "Create Employee entity",
            }
        ],
        "architecture": {
            "style": "layered",
            "overview": "Layered Spring Boot application",
        },
    }


def valid_generation_result():
    return CodeGeneratorOutput(
        generated_files=[
            GeneratedFile(
                file_path="pom.xml",
                file_name="pom.xml",
                file_type="xml",
                content="<project></project>",
                description="Maven project configuration",
            ),
            GeneratedFile(
                file_path="src/main/java/com/example/Employee.java",
                file_name="Employee.java",
                file_type="java",
                content="public class Employee {}",
                description="Employee entity",
            ),
        ],
        generation_status="completed",
        generation_summary="Generated employee application files.",
    )


@patch("src.agent.nodes.code_generator_node.generate_code")
def test_code_generator_node_returns_generated_files(
    mock_generate_code,
):
    mock_generate_code.return_value = valid_generation_result()

    result = code_generator_node(valid_state())

    assert len(result["generated_files"]) == 2
    assert result["generated_files"][0]["file_name"] == "pom.xml"
    assert result["generation_status"] == "completed"


@patch("src.agent.nodes.code_generator_node.generate_code")
def test_code_generator_node_passes_correct_inputs(
    mock_generate_code,
):
    mock_generate_code.return_value = valid_generation_result()

    state = valid_state()

    code_generator_node(state)

    mock_generate_code.assert_called_once_with(
        user_request=state["user_request"],
        planner_output={
            "project_name": state["project_name"],
            "project_overview": state["project_overview"],
            "language": state["language"],
            "framework": state["framework"],
            "build_tool": state["build_tool"],
            "requirements": state["requirements"],
            "implementation_plan": state["implementation_plan"],
        },
        architecture=state["architecture"],
    )


@patch("src.agent.nodes.code_generator_node.generate_code")
def test_code_generator_node_returns_generation_summary(
    mock_generate_code,
):
    mock_generate_code.return_value = valid_generation_result()

    result = code_generator_node(valid_state())

    assert result["generation_summary"] == (
        "Generated employee application files."
    )
    assert result["workflow_status"] == "code_generation_completed"


@patch("src.agent.nodes.code_generator_node.generate_code")
def test_code_generator_node_returns_generation_errors(
    mock_generate_code,
):
    generation_result = CodeGeneratorOutput(
        generated_files=[
            GeneratedFile(
                file_path="pom.xml",
                file_name="pom.xml",
                file_type="xml",
                content="<project></project>",
                description="Maven configuration",
            )
        ],
        generation_status="partial",
        generation_errors=["Could not generate EmployeeController.java"],
        generation_summary="Partially generated application.",
    )

    mock_generate_code.return_value = generation_result

    result = code_generator_node(valid_state())

    assert result["generation_status"] == "partial"
    assert result["generation_errors"] == [
        "Could not generate EmployeeController.java"
    ]