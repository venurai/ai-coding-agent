from src.agent.nodes import planner_validation_node as validation_module


def valid_state():
    return {
        "user_request": "Create employee management API",
        "project_name": "employee-management",
        "project_overview": "Employee management REST API",
        "language": "java",
        "framework": "spring-boot",
        "build_tool": "maven",
        "implementation_plan": [
            {
                "task_id": 1,
                "title": "Create Maven project",
                "description": "Initialize Spring Boot project",
                "dependencies": [],
                "acceptance_criteria": [
                    "Project builds successfully"
                ],
            }
        ],
    }


def test_validation_node_approves_valid_plan():
    result = validation_module.planner_validation_node(
        valid_state()
    )

    assert result["planner_validation_status"] == "valid"
    assert result["planner_validation_errors"] == []
    assert result["planner_approved"] is True


def test_validation_node_rejects_invalid_plan():
    state = valid_state()
    state["project_name"] = ""

    result = validation_module.planner_validation_node(state)

    assert result["planner_validation_status"] == "invalid"
    assert result["planner_approved"] is False
    assert len(result["planner_validation_errors"]) > 0


def test_validation_node_handles_missing_project_overview():
    state = valid_state()
    del state["project_overview"]

    result = validation_module.planner_validation_node(state)

    assert result["planner_validation_status"] == "invalid"
    assert result["planner_approved"] is False
    assert any(
        "Project overview cannot be empty."
        in error
        for error in result["planner_validation_errors"]
    )