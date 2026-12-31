from typing import Literal

from src.agent.state import CodingAgentState


def route_after_validation(
    state: CodingAgentState,
) -> Literal["approved", "rejected"]:
    """
    Determine the next route based on planner validation.
    """

    if state.get("planner_approved", False):
        return "approved"

    return "rejected"