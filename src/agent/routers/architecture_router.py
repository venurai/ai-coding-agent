from typing import Literal

from src.agent.state import CodingAgentState


def route_after_architecture_validation(
    state: CodingAgentState,
) -> Literal["approved", "rejected"]:
    """
    Route workflow based on architecture validation.
    """

    if state.get("architecture_approved", False):
        return "approved"

    return "rejected"