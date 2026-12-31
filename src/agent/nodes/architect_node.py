from typing import Any

from src.agent.state import CodingAgentState
from src.services.architect_service import generate_architecture


def architect_node(
    state: CodingAgentState,
) -> dict[str, Any]:
    """
    Generate technical architecture from validated Planner output.
    """

    architect_data = {
        "user_request": state["user_request"],
        "project_name": state["project_name"],
        "project_overview": state["project_overview"],
        "language": state["language"],
        "framework": state.get("framework"),
        "build_tool": state.get("build_tool"),
        "requirements": state.get("requirements", {}),
        "implementation_plan": state.get(
            "implementation_plan", []
        ),
    }

    architecture_result = generate_architecture(
        architect_data
    )

    return {
        "architecture": architecture_result.model_dump(),
        "workflow_status": "architecture_completed",
    }