
from src.agent.state import CodingAgentState


def test_user_request_is_required():

    assert "user_request" in CodingAgentState.__required_keys__


def test_project_fields_are_optional():

    assert "project_name" in CodingAgentState.__optional_keys__
    assert "language" in CodingAgentState.__optional_keys__
    assert "framework" in CodingAgentState.__optional_keys__


def test_execution_fields_are_optional():

    assert "build_status" in CodingAgentState.__optional_keys__
    assert "test_status" in CodingAgentState.__optional_keys__
    assert "execution_errors" in CodingAgentState.__optional_keys__


def test_initial_state_can_contain_only_user_request():

    state: CodingAgentState = {
        "user_request": "Create employee management API"
    }

    assert state["user_request"] == "Create employee management API"
    assert "project_name" not in state
    assert "generated_files" not in state


def test_state_can_be_updated_with_planner_information():

    state: CodingAgentState = {
        "user_request": "Create employee management API"
    }

    state.update({
        "project_name": "employee-management",
        "language": "java",
        "framework": "spring-boot",
        "build_tool": "maven",
    })

    assert state["project_name"] == "employee-management"
    assert state["language"] == "java"
    assert state["framework"] == "spring-boot"
