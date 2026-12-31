from unittest.mock import MagicMock, patch

from src.models.code_generator_output import (
    CodeGeneratorOutput,
    GeneratedFile,
)
from src.services.code_generator_service import generate_code


def valid_output():
    return CodeGeneratorOutput(
        generated_files=[
            GeneratedFile(
                file_path="pom.xml",
                file_name="pom.xml",
                file_type="xml",
                content="<project></project>",
                description="Maven configuration",
            )
        ],
        generation_status="completed",
        generation_summary="Generated Maven project configuration.",
    )


@patch("src.services.code_generator_service.ChatOpenAI")
@patch("src.services.code_generator_service.get_settings")
def test_generate_code_returns_structured_output(
    mock_settings,
    mock_chat_openai,
):
    mock_settings.return_value.openai_model = "test-model"
    mock_settings.return_value.openai_api_key = "test-key"

    expected_output = valid_output()

    mock_llm = MagicMock()
    mock_structured_llm = MagicMock()
    mock_chain = MagicMock()

    mock_chat_openai.return_value = mock_llm
    mock_llm.with_structured_output.return_value = mock_structured_llm

    mock_structured_llm.__ror__ = MagicMock(
        return_value=mock_chain
    )
    mock_chain.invoke.return_value = expected_output

    with patch(
        "src.services.code_generator_service.ChatPromptTemplate"
    ) as mock_prompt:
        mock_prompt.from_messages.return_value = MagicMock(
            __or__=MagicMock(return_value=mock_chain)
        )

        result = generate_code(
            user_request="Create an employee API",
            planner_output={"project_name": "employee-management"},
            architecture={"style": "layered"},
        )

    assert isinstance(result, CodeGeneratorOutput)
    assert result.generation_status == "completed"
    assert result.generated_files[0].file_name == "pom.xml"
    mock_chain.invoke.assert_called_once()