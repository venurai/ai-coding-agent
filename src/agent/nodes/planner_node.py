from typing import Any

from src.agent.state import CodingAgentState
from src.services.planner_service import generate_plan


def planner_node(state: CodingAgentState) -> dict[str, Any]:
    """
    Analyze the user's request and update the coding agent state.
    """

    user_request = state["user_request"]

    planner_result = generate_plan(user_request)

    return {
        # Project information
        "project_name": planner_result.project_name,
        "project_overview": planner_result.project_overview,
        "language": planner_result.language,
        "framework": planner_result.framework,
        "build_tool": planner_result.build_tool,

        # Requirements
        "requirements": {
            "functional_requirements": (
                planner_result.functional_requirements
            ),
            "non_functional_requirements": (
                planner_result.non_functional_requirements
            ),
            "business_rules": planner_result.business_rules,
            "assumptions": planner_result.assumptions,
            "open_questions": planner_result.open_questions,
        },

        # Implementation plan
        "implementation_plan": [
            task.model_dump()
            for task in planner_result.implementation_plan
        ],

        # Workflow control
        "workflow_status": "planning_completed",
    }