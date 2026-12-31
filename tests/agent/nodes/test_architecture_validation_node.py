from src.agent.nodes.architecture_validation_node import (
    architecture_validation_node,
)


def valid_architecture():
    return {
        "architecture_style": "Layered Architecture",
        "architecture_overview": "Employee management API.",
        "components": [
            {
                "name": "EmployeeService",
                "package_name": "com.example.employee.service",
                "responsibility": "Employee business logic.",
            }
        ],
        "package_structure": [
            "com.example.employee.service",
        ],
        "api_design": [
            {
                "method": "GET",
                "path": "/api/employees",
                "description": "Returns employees.",
                "request_model": None,
                "response_model": "List<EmployeeResponse>",
            }
        ],
        "data_models": [
            {
                "name": "Employee",
                "fields": ["id: Long", "email: String"],
                "relationships": [],
            }
        ],
        "dependencies": ["spring-boot-starter-web"],
        "security_design": ["Validate incoming requests."],
        "exception_handling": ["Global exception handler."],
        "testing_strategy": ["JUnit 5"],
        "design_decisions": ["Use layered architecture."],
    }


def test_architecture_validation_node_accepts_valid_architecture():
    state = {
        "architecture": valid_architecture(),
    }

    result = architecture_validation_node(state)

    assert result["architecture_validation_status"] == "valid"
    assert result["architecture_validation_errors"] == []
    assert result["architecture_approved"] is True


def test_architecture_validation_node_rejects_invalid_architecture():
    architecture = valid_architecture()
    architecture["architecture_style"] = ""

    state = {
        "architecture": architecture,
    }

    result = architecture_validation_node(state)

    assert result["architecture_validation_status"] == "invalid"
    assert len(result["architecture_validation_errors"]) > 0
    assert result["architecture_approved"] is False


def test_architecture_validation_node_handles_missing_architecture():
    state = {}

    result = architecture_validation_node(state)

    assert result["architecture_validation_status"] == "invalid"
    assert result["architecture_approved"] is False
    assert (
        "Architecture style cannot be empty."
        in result["architecture_validation_errors"]
    )