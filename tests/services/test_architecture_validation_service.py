
import pytest

from src.services.architecture_validation_service import (
    validate_architecture_output,
)


@pytest.fixture
def valid_architecture():
    return {
        "architecture_style": "Layered Architecture",
        "architecture_overview": "Employee management REST API.",
        "components": [
            {
                "name": "EmployeeService",
                "package_name": "com.example.employee.service",
                "responsibility": "Employee business logic.",
            },
            {
                "name": "EmployeeController",
                "package_name": "com.example.employee.controller",
                "responsibility": "Handles REST requests.",
            },
        ],
        "package_structure": [
            "com.example.employee.service",
            "com.example.employee.controller",
            "com.example.employee.repository",
        ],
        "api_design": [
            {
                "method": "GET",
                "path": "/api/employees",
                "description": "Returns employees.",
                "request_model": None,
                "response_model": "List<EmployeeResponse>",
            },
            {
                "method": "POST",
                "path": "/api/employees",
                "description": "Creates an employee.",
                "request_model": "EmployeeRequest",
                "response_model": "EmployeeResponse",
            },
        ],
        "data_models": [
            {
                "name": "Employee",
                "fields": [
                    "id: Long",
                    "firstName: String",
                    "email: String",
                ],
                "relationships": [],
            }
        ],
        "dependencies": [
            "spring-boot-starter-web",
            "spring-boot-starter-data-jpa",
        ],
        "security_design": ["Validate incoming requests."],
        "exception_handling": ["Global exception handler."],
        "testing_strategy": ["JUnit 5"],
        "design_decisions": ["Use layered architecture."],
    }


def test_valid_architecture_returns_no_errors(valid_architecture):
    errors = validate_architecture_output(valid_architecture)

    assert errors == []


def test_missing_architecture_style_is_invalid(valid_architecture):
    valid_architecture["architecture_style"] = ""

    errors = validate_architecture_output(valid_architecture)

    assert "Architecture style cannot be empty." in errors


def test_missing_architecture_overview_is_invalid(valid_architecture):
    valid_architecture["architecture_overview"] = ""

    errors = validate_architecture_output(valid_architecture)

    assert "Architecture overview cannot be empty." in errors


def test_empty_components_are_invalid(valid_architecture):
    valid_architecture["components"] = []

    errors = validate_architecture_output(valid_architecture)

    assert "Architecture must contain at least one component." in errors


def test_duplicate_component_names_are_invalid(valid_architecture):
    valid_architecture["components"].append(
        valid_architecture["components"][0].copy()
    )

    errors = validate_architecture_output(valid_architecture)

    assert "Duplicate component name: EmployeeService." in errors


def test_missing_component_package_is_invalid(valid_architecture):
    valid_architecture["package_structure"].remove(
        "com.example.employee.service"
    )

    errors = validate_architecture_output(valid_architecture)

    assert any(
        "missing from package structure" in error
        for error in errors
    )


def test_invalid_http_method_is_rejected(valid_architecture):
    valid_architecture["api_design"][0]["method"] = "INVALID"

    errors = validate_architecture_output(valid_architecture)

    assert "Invalid HTTP method: INVALID." in errors


def test_invalid_api_path_is_rejected(valid_architecture):
    valid_architecture["api_design"][0]["path"] = "api/employees"

    errors = validate_architecture_output(valid_architecture)

    assert any("Invalid API path" in error for error in errors)


def test_duplicate_api_endpoints_are_rejected(valid_architecture):
    valid_architecture["api_design"].append(
        valid_architecture["api_design"][0].copy()
    )

    errors = validate_architecture_output(valid_architecture)

    assert any("Duplicate API endpoint" in error for error in errors)


def test_empty_data_model_fields_are_rejected(valid_architecture):
    valid_architecture["data_models"][0]["fields"] = []

    errors = validate_architecture_output(valid_architecture)

    assert any(
        "must contain at least one field" in error
        for error in errors
    )


def test_duplicate_dependencies_are_rejected(valid_architecture):
    valid_architecture["dependencies"].append(
        "spring-boot-starter-web"
    )

    errors = validate_architecture_output(valid_architecture)

    assert (
        "Duplicate dependency: spring-boot-starter-web."
        in errors
    )


def test_malformed_component_is_handled(valid_architecture):
    valid_architecture["components"].append("invalid-component")

    errors = validate_architecture_output(valid_architecture)

    assert "Architecture component must be an object." in errors
