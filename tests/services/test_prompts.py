from src.prompts.coding_prompts import REQUEST_ANALYSIS_PROMPT


def test_request_analysis_prompt_has_expected_variables():

    expected_variables = {
        "user_request",
        "language",
        "framework",
        "build_tool",
    }

    assert set(REQUEST_ANALYSIS_PROMPT.input_variables) == expected_variables


def test_request_analysis_prompt_formats_user_input():

    messages = REQUEST_ANALYSIS_PROMPT.format_messages(
        user_request="Create employee management REST API",
        language="Java",
        framework="Spring Boot",
        build_tool="Maven",
    )

    assert len(messages) == 2

    system_message = messages[0]
    human_message = messages[1]

    assert "Senior Software Requirements Analyst" in system_message.content

    assert "Create employee management REST API" in human_message.content

    assert "Java" in human_message.content

    assert "Spring Boot" in human_message.content

    assert "Maven" in human_message.content


def test_request_analysis_prompt_restricts_code_generation():

    messages = REQUEST_ANALYSIS_PROMPT.format_messages(
        user_request="Create employee management REST API",
        language="Java",
        framework="Spring Boot",
        build_tool="Maven",
    )

    system_message = messages[0]

    assert "Do not generate source code" in system_message.content