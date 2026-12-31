from langchain_core.messages import HumanMessage, SystemMessage

from src.prompts.planner_prompt import (
    PLANNER_PROMPT,
    PLANNER_SYSTEM_PROMPT,
)


def test_planner_prompt_has_expected_input_variable():

    assert PLANNER_PROMPT.input_variables == [
        "user_request"
    ]


def test_planner_prompt_contains_system_message():

    messages = PLANNER_PROMPT.invoke(
        {
            "user_request": "Create employee management API"
        }
    ).messages

    assert isinstance(messages[0], SystemMessage)

    assert "Senior Software Planning Engineer" in (
        messages[0].content
    )


def test_planner_prompt_contains_user_request():

    user_request = "Create employee management API"

    messages = PLANNER_PROMPT.invoke(
        {
            "user_request": user_request
        }
    ).messages

    assert isinstance(messages[1], HumanMessage)

    assert user_request in messages[1].content


def test_planner_prompt_does_not_instruct_code_generation():

    assert "Do not generate application source code" in (
        PLANNER_SYSTEM_PROMPT
    )


def test_planner_prompt_contains_implementation_plan_section():

    assert "implementation_plan" in PLANNER_SYSTEM_PROMPT