
from src.prompts.architect_prompt import (
    ARCHITECT_PROMPT,
    ARCHITECT_SYSTEM_PROMPT,
)


def test_architect_system_prompt_contains_responsibilities():
    assert "Senior Software Architect" in ARCHITECT_SYSTEM_PROMPT
    assert "technical architecture" in ARCHITECT_SYSTEM_PROMPT
    assert "Do not generate source code" in ARCHITECT_SYSTEM_PROMPT


def test_architect_system_prompt_contains_architecture_guidelines():
    assert "separation of concerns" in ARCHITECT_SYSTEM_PROMPT
    assert "maintainable" in ARCHITECT_SYSTEM_PROMPT
    assert "security" in ARCHITECT_SYSTEM_PROMPT


def test_architect_prompt_contains_planner_context():
    messages = ARCHITECT_PROMPT.format_messages(
        user_request="Build an employee management API",
        project_name="employee-management",
        project_overview="Employee management REST API",
        language="java",
        framework="spring-boot",
        build_tool="maven",
        requirements={"functional_requirements": ["Create employees"]},
        implementation_plan=[],
    )

    human_message = messages[1].content

    assert "employee-management" in human_message
    assert "java" in human_message
    assert "spring-boot" in human_message
    assert "maven" in human_message
    assert "Create employees" in human_message
