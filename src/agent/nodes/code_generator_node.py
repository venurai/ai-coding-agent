from typing import Any

from src.agent.state import CodingAgentState
from src.services.code_generator_service import generate_code


def code_generator_node(
    state: CodingAgentState,
) -> dict[str, Any]:
    """
    Generate application source files using approved
    Planner requirements and Architect design.
    """

    planner_output = {
    "project_name": state.get("project_name", ""),
    "project_overview": state.get("project_overview", ""),
    "language": state.get("language", "Java"),
    "framework": state.get("framework"),
    "build_tool": state.get("build_tool"),
    "requirements": state.get("requirements", {}),
    "implementation_plan": state.get("implementation_plan", []),
}

    architecture = state["architecture"]

    generation_result = generate_code(
        user_request=state["user_request"],
        planner_output=planner_output,
        architecture=architecture,
    )

    return {
        "generated_files": [
            generated_file.model_dump()
            for generated_file in generation_result.generated_files
        ],
        "generation_status": generation_result.generation_status,
        "generation_errors": generation_result.generation_errors,
        "generation_summary": generation_result.generation_summary,
        "workflow_status": "code_generation_completed",
    }