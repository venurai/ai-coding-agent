
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from src.config.settings import get_settings
from src.models.code_generator_output import CodeGeneratorOutput
from src.prompts.code_generator_prompt import (
    CODE_GENERATOR_SYSTEM_PROMPT,
)


def generate_code(
    user_request: str,
    planner_output: dict,
    architecture: dict,
) -> CodeGeneratorOutput:
    """Generate application source files using the approved design."""

    settings = get_settings()

    llm = ChatOpenAI(
        model=settings.openai_model,
        api_key=settings.openai_api_key,
    )

    structured_llm = llm.with_structured_output(
        CodeGeneratorOutput
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", CODE_GENERATOR_SYSTEM_PROMPT),
            (
                "human",
                """
                ORIGINAL USER REQUEST:
                {user_request}

                APPROVED PLANNER OUTPUT:
                {planner_output}

                APPROVED ARCHITECTURE:
                {architecture}

                Generate the complete application source files.
                """,
            ),
        ]
    )

    chain = prompt | structured_llm

    result = chain.invoke(
        {
            "user_request": user_request,
            "planner_output": str(planner_output),
            "architecture": str(architecture),
        }
    )

    return result
