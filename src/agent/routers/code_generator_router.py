from src.agent.state import CodingAgentState


def route_after_code_generation_validation(
    state: CodingAgentState,
) -> str:
    if state.get("code_generation_approved", False):
        return "approved"

    return "rejected"