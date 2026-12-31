from langchain_core.runnables import Runnable

from src.models.architecture_output import ArchitectureOutput
from src.prompts.architect_prompt import ARCHITECT_PROMPT
from src.services.llm_service import get_llm


def get_architect_chain() -> Runnable:
    """
    Create the Architect LLM chain with structured output.
    """

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        ArchitectureOutput
    )

    architect_chain = ARCHITECT_PROMPT | structured_llm

    return architect_chain


def generate_architecture(
    architect_data: dict,
) -> ArchitectureOutput:
    """
    Generate technical architecture using Planner output.
    """

    architect_chain = get_architect_chain()

    result = architect_chain.invoke(architect_data)

    return result