from typing import Any

from src.agent.state import CodingAgentState
from src.services.code_generation_validation_service import (
    validate_generated_code,
)


def code_generation_validation_node(
    state: CodingAgentState,
) -> dict[str, Any]:
    """
    Validate generated source files before filesystem writing.
    """

    generated_files = state.get("generated_files", [])
    architecture = state.get("architecture", {})
    generation_status = state.get("generation_status", "failed")

    validation_errors = validate_generated_code(
        generated_files=generated_files,
        architecture=architecture,
        generation_status=generation_status,
    )

    approved = len(validation_errors) == 0

    return {
        "code_generation_validation_status": (
            "passed" if approved else "failed"
        ),
        "code_generation_validation_errors": validation_errors,
        "code_generation_approved": approved,
        "workflow_status": (
            "code_generation_approved"
            if approved
            else "code_generation_validation_failed"
        ),
    }