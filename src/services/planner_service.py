from langchain_core.runnables import Runnable

from src.models.planner_output import PlannerOutput
from src.prompts.planner_prompt import PLANNER_PROMPT
from src.services.llm_service import get_llm


def get_planner_chain() -> Runnable:
    """
    Create a Planner chain that returns validated Pydantic output.
    """

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        PlannerOutput
    )

    planner_chain = PLANNER_PROMPT | structured_llm

    return planner_chain


def generate_plan(user_request: str) -> PlannerOutput:
    """
    Generate a structured implementation plan.
    """

    planner_chain = get_planner_chain()

    result = planner_chain.invoke(
        {
            "user_request": user_request
        }
    )

    return result