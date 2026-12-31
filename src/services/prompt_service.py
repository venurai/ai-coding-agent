from langchain_core.messages import AIMessage

from src.prompts.coding_prompts import REQUEST_ANALYSIS_PROMPT
from src.services.llm_service import get_llm


def analyze_user_request(
    user_request: str,
    language: str,
    framework: str,
    build_tool: str,
) -> AIMessage:

    llm = get_llm()

    chain = REQUEST_ANALYSIS_PROMPT | llm

    response = chain.invoke(
        {
            "user_request": user_request,
            "language": language,
            "framework": framework,
            "build_tool": build_tool,
        }
    )

    return response