
from unittest.mock import MagicMock

from src.cli import planner_cli


# ---------------------------------------------------------
# run_planner()
# ---------------------------------------------------------

def test_run_planner_invokes_graph(monkeypatch):
    expected_result = {
        "user_request": "Create an employee API",
        "project_name": "employee-management",
        "workflow_status": "planning_completed",
    }

    parent_directory = "C:/generated-projects"

    class FakeGraph:
        def invoke(self, initial_state):
            assert initial_state["user_request"] == "Create an employee API"
            assert initial_state["project_parent_directory"] == parent_directory
            assert initial_state["workflow_status"] == "planning_started"
            return expected_result

    monkeypatch.setattr(
        planner_cli,
        "build_planner_graph",
        lambda: FakeGraph(),
    )

    result = planner_cli.run_planner(
        "Create an employee API",
        parent_directory,
    )

    assert result == expected_result


# ---------------------------------------------------------
# display_plan()
# ---------------------------------------------------------

def test_display_plan_prints_project_details(capsys):
    result = {
        "project_name": "employee-management",
        "project_overview": "Employee management REST API",
        "language": "Java",
        "framework": "Spring Boot",
        "build_tool": "Maven",
        "requirements": {
            "functional_requirements": [
                "Create employee",
                "Update employee",
            ],
            "non_functional_requirements": [
                "Secure REST APIs",
            ],
        },
        "implementation_plan": [
            {
                "task_id": 1,
                "title": "Create employee API",
                "description": "Implement employee creation endpoint",
                "dependencies": [],
                "acceptance_criteria": [
                    "API returns HTTP 201",
                ],
            }
        ],
        "workflow_status": "planning_completed",
    }

    planner_cli.display_plan(result)

    output = capsys.readouterr().out

    assert "PROJECT DETAILS" in output
    assert "employee-management" in output
    assert "Employee management REST API" in output
    assert "Java" in output
    assert "Spring Boot" in output
    assert "Maven" in output
    assert "Create employee" in output
    assert "Secure REST APIs" in output
    assert "Create employee API" in output
    assert "API returns HTTP 201" in output
    assert "planning_completed" in output


# ---------------------------------------------------------
# display_validation_result()
# ---------------------------------------------------------

def test_display_validation_result_for_valid_plan(capsys):
    result = {
        "planner_validation_status": "valid",
        "planner_approved": True,
        "planner_validation_errors": [],
    }

    planner_cli.display_validation_result(result)

    output = capsys.readouterr().out

    assert "PLANNER VALIDATION" in output
    assert "VALID" in output
    assert "Planner Approved: YES" in output
    assert "No validation errors found." in output


def test_display_validation_result_for_invalid_plan(capsys):
    result = {
        "planner_validation_status": "invalid",
        "planner_approved": False,
        "planner_validation_errors": [
            "Project name is missing.",
            "Implementation plan is empty.",
        ],
    }

    planner_cli.display_validation_result(result)

    output = capsys.readouterr().out

    assert "INVALID" in output
    assert "Planner Approved: NO" in output
    assert "Project name is missing." in output
    assert "Implementation plan is empty." in output


# ---------------------------------------------------------
# display_architecture()
# ---------------------------------------------------------

def test_display_architecture(capsys):
    architecture = {
        "architecture_style": "Layered Architecture",
        "architecture_overview": "Spring Boot REST application",
        "components": [
            {
                "name": "EmployeeController",
                "package_name": "com.example.controller",
                "responsibility": "Handles employee HTTP requests",
            }
        ],
        "package_structure": [
            "com.example.controller",
            "com.example.service",
            "com.example.repository",
        ],
        "api_design": [
            {
                "method": "POST",
                "path": "/api/employees",
                "description": "Create employee",
                "request_model": "CreateEmployeeRequest",
                "response_model": "EmployeeResponse",
            }
        ],
        "data_models": [
            {
                "name": "Employee",
                "fields": ["id", "name", "email"],
                "relationships": ["Department"],
            }
        ],
        "dependencies": ["spring-boot-starter-web"],
        "security_design": ["Spring Security"],
        "exception_handling": ["Global exception handler"],
        "testing_strategy": ["JUnit 5"],
        "design_decisions": ["Use layered architecture"],
    }

    planner_cli.display_architecture(architecture)

    output = capsys.readouterr().out

    assert "ARCHITECTURE DESIGN" in output
    assert "Layered Architecture" in output
    assert "Spring Boot REST application" in output
    assert "EmployeeController" in output
    assert "com.example.controller" in output
    assert "POST" in output
    assert "/api/employees" in output
    assert "CreateEmployeeRequest" in output
    assert "EmployeeResponse" in output
    assert "Employee" in output
    assert "spring-boot-starter-web" in output
    assert "Spring Security" in output
    assert "Global exception handler" in output
    assert "JUnit 5" in output
    assert "Use layered architecture" in output


def test_display_architecture_with_empty_optional_sections(capsys):
    architecture = {
        "architecture_style": "Layered Architecture",
        "architecture_overview": "Basic application",
        "components": [],
        "package_structure": [],
        "api_design": [],
        "data_models": [],
        "dependencies": [],
        "security_design": [],
        "exception_handling": [],
        "testing_strategy": [],
        "design_decisions": [],
    }

    planner_cli.display_architecture(architecture)

    output = capsys.readouterr().out

    assert "No API endpoints defined." in output
    assert "No data models defined." in output
    assert "Not specified." in output


# ---------------------------------------------------------
# _display_architecture_section()
# ---------------------------------------------------------

def test_display_architecture_section_with_items(capsys):
    planner_cli._display_architecture_section(
        "DEPENDENCIES",
        ["spring-boot-starter-web", "spring-boot-starter-data-jpa"],
    )

    output = capsys.readouterr().out

    assert "DEPENDENCIES" in output
    assert "spring-boot-starter-web" in output
    assert "spring-boot-starter-data-jpa" in output


def test_display_architecture_section_without_items(capsys):
    planner_cli._display_architecture_section("DEPENDENCIES", [])

    output = capsys.readouterr().out

    assert "DEPENDENCIES" in output
    assert "Not specified." in output


# ---------------------------------------------------------
# display_architecture_validation_result()
# ---------------------------------------------------------

def test_display_architecture_validation_result(capsys):
    state = {
        "architecture_validation_status": "valid",
        "architecture_validation_errors": [],
    }

    planner_cli.display_architecture_validation_result(state)

    output = capsys.readouterr().out

    assert "ARCHITECTURE VALIDATION" in output
    assert "VALID" in output
    assert "No validation errors found." in output


def test_display_architecture_validation_errors(capsys):
    state = {
        "architecture_validation_status": "invalid",
        "architecture_validation_errors": [
            "Architecture style is missing.",
            "No components defined.",
        ],
    }

    planner_cli.display_architecture_validation_result(state)

    output = capsys.readouterr().out

    assert "INVALID" in output
    assert "Architecture style is missing." in output
    assert "No components defined." in output


# ---------------------------------------------------------
# main()
# ---------------------------------------------------------

def test_main_rejects_empty_request(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "")

    planner_cli.main()

    output = capsys.readouterr().out

    assert "Project request cannot be empty." in output


def test_main_executes_planner(monkeypatch, capsys):
    expected_result = {
        "project_name": "employee-management",
        "project_overview": "Employee management REST API",
        "language": "Java",
        "framework": "Spring Boot",
        "build_tool": "Maven",
        "requirements": {
            "functional_requirements": ["Create employee"],
            "non_functional_requirements": ["Secure API"],
        },
        "implementation_plan": [],
        "planner_validation_status": "valid",
        "planner_approved": True,
        "workflow_status": "planning_completed",
    }

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Create an employee management API",
    )

    monkeypatch.setattr(
        planner_cli,
        "run_planner",
        lambda user_request: expected_result,
    )

    display_plan_mock = MagicMock()
    monkeypatch.setattr(
        planner_cli,
        "display_plan",
        display_plan_mock,
    )

    planner_cli.main()

    output = capsys.readouterr().out

    assert "Generating your project plan..." in output
    display_plan_mock.assert_called_once_with(expected_result)
    assert "Planner execution completed." in output


def test_main_stops_when_planner_validation_fails(monkeypatch, capsys):
    invalid_result = {
        "planner_validation_status": "invalid",
        "planner_approved": False,
        "planner_validation_errors": ["Project name is missing."],
    }

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Create an employee management API",
    )

    monkeypatch.setattr(
        planner_cli,
        "run_planner",
        lambda user_request: invalid_result,
    )

    display_plan_mock = MagicMock()
    monkeypatch.setattr(
        planner_cli,
        "display_plan",
        display_plan_mock,
    )

    planner_cli.main()

    output = capsys.readouterr().out

    assert "Planner execution stopped." in output
    display_plan_mock.assert_not_called()


def test_main_displays_approved_architecture(monkeypatch, capsys):
    architecture = {
        "architecture_style": "Layered Architecture",
        "architecture_overview": "Spring Boot application",
        "components": [],
        "package_structure": [],
        "api_design": [],
        "data_models": [],
        "dependencies": [],
        "security_design": [],
        "exception_handling": [],
        "testing_strategy": [],
        "design_decisions": [],
    }

    result = {
        "project_name": "employee-management",
        "planner_validation_status": "valid",
        "planner_approved": True,
        "architecture": architecture,
        "architecture_validation_status": "valid",
        "architecture_validation_errors": [],
        "architecture_approved": True,
    }

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Create an employee management API",
    )
    monkeypatch.setattr(
        planner_cli,
        "run_planner",
        lambda user_request: result,
    )

    planner_cli.main()

    output = capsys.readouterr().out

    assert "ARCHITECTURE DESIGN" in output
    assert "ARCHITECTURE VALIDATION" in output
    assert "Architecture approved." in output


def test_main_stops_when_architecture_validation_fails(monkeypatch, capsys):
    result = {
        "planner_validation_status": "valid",
        "planner_approved": True,
        "architecture": {
            "architecture_style": "Layered Architecture",
            "architecture_overview": "Spring Boot application",
            "components": [],
            "package_structure": [],
            "api_design": [],
            "data_models": [],
            "dependencies": [],
            "security_design": [],
            "exception_handling": [],
            "testing_strategy": [],
            "design_decisions": [],
        },
        "architecture_validation_status": "invalid",
        "architecture_validation_errors": ["Architecture style is invalid."],
        "architecture_approved": False,
    }

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Create an employee management API",
    )
    monkeypatch.setattr(
        planner_cli,
        "run_planner",
        lambda user_request: result,
    )

    planner_cli.main()

    output = capsys.readouterr().out

    assert "Architecture validation failed." in output
    assert "Architecture style is invalid." in output
    assert "The architecture needs correction before code generation." in output
    assert "Architecture approved." not in output
