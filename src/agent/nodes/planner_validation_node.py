from typing import Any

from src.agent.state import CodingAgentState
from src.services.planner_validation_service import (
    validate_planner_output,
)


def planner_validation_node(
    state: CodingAgentState,
) -> dict[str, Any]:
    """
    Validate the generated planner output.
    """

    planner_data = {
        "project_name": state.get("project_name", ""),
        "project_overview": state.get("project_overview", ""),
        "language": state.get("language", ""),
        "implementation_plan": state.get(
            "implementation_plan", []
        ),
    }

    validation_errors = validate_planner_output(planner_data)

    is_valid = len(validation_errors) == 0

    return {
        "planner_validation_status": (
            "valid" if is_valid else "invalid"
        ),
        "planner_validation_errors": validation_errors,
        "planner_approved": is_valid,
    }