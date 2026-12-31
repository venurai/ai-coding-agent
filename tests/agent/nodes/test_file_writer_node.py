
from unittest.mock import patch

from src.agent.nodes.file_writer_node import file_writer_node
from src.models.file_writer_output import (
    FileWriteResult,
    FileWriterOutput,
)


def valid_state():
    return {
        "user_request": "Create an employee management API",
        "code_generation_approved": True,
        "project_destination_approved": True,
        "project_destination_status": "valid",
        "project_path": "C:/projects/employee-management",
        "generated_files": [
            {
                "file_path": "README.md",
                "content": "# Employee Management",
            },
            {
                "file_path": "pom.xml",
                "content": "<project></project>",
            },
        ],
    }


@patch("src.agent.nodes.file_writer_node.FileWriterService")
def test_file_writer_node_success(mock_service_class):

    mock_service = mock_service_class.return_value

    mock_service.write_project_files.return_value = FileWriterOutput(
        project_path="C:/projects/employee-management",
        write_status="completed",
        total_files=2,
        successful_files=2,
        failed_files=0,
        file_results=[
            FileWriteResult(
                file_path="README.md",
                status="written",
            ),
            FileWriteResult(
                file_path="pom.xml",
                status="written",
            ),
        ],
    )

    state = valid_state()

    result = file_writer_node(state)

    mock_service.write_project_files.assert_called_once_with(
        project_path="C:/projects/employee-management",
        generated_files=state["generated_files"],
        destination_approved=True,
    )

    assert result["file_write_status"] == "completed"
    assert result["file_write_errors"] == []
    assert len(result["file_write_results"]) == 2
    assert "Successfully written: 2" in result["file_write_summary"]


@patch("src.agent.nodes.file_writer_node.FileWriterService")
def test_file_writer_node_rejects_unapproved_code_generation(
    mock_service_class,
):
    state = valid_state()
    state["code_generation_approved"] = False

    result = file_writer_node(state)

    mock_service_class.assert_not_called()

    assert result["file_write_status"] == "failed"
    assert result["file_write_errors"]
    assert result["file_write_results"] == []


@patch("src.agent.nodes.file_writer_node.FileWriterService")
def test_file_writer_node_rejects_unapproved_destination(
    mock_service_class,
):
    state = valid_state()
    state["project_destination_approved"] = False

    result = file_writer_node(state)

    mock_service_class.assert_not_called()

    assert result["file_write_status"] == "failed"
    assert result["file_write_errors"]
    assert result["file_write_results"] == []


@patch("src.agent.nodes.file_writer_node.FileWriterService")
def test_file_writer_node_rejects_invalid_destination(
    mock_service_class,
):
    state = valid_state()
    state["project_destination_status"] = "invalid"

    result = file_writer_node(state)

    mock_service_class.assert_not_called()

    assert result["file_write_status"] == "failed"
    assert result["file_write_errors"]


@patch("src.agent.nodes.file_writer_node.FileWriterService")
def test_file_writer_node_rejects_missing_project_path(
    mock_service_class,
):
    state = valid_state()
    state["project_path"] = ""

    result = file_writer_node(state)

    mock_service_class.assert_not_called()

    assert result["file_write_status"] == "failed"
    assert result["file_write_errors"]


@patch("src.agent.nodes.file_writer_node.FileWriterService")
def test_file_writer_node_handles_partial_write(
    mock_service_class,
):
    mock_service = mock_service_class.return_value

    mock_service.write_project_files.return_value = FileWriterOutput(
        project_path="C:/projects/employee-management",
        write_status="partial",
        total_files=2,
        successful_files=1,
        failed_files=1,
        file_results=[
            FileWriteResult(
                file_path="README.md",
                status="written",
            ),
            FileWriteResult(
                file_path="pom.xml",
                status="failed",
                error="Permission denied",
            ),
        ],
        write_errors=["Permission denied"],
    )

    result = file_writer_node(valid_state())

    assert result["file_write_status"] == "partial"
    assert len(result["file_write_results"]) == 2
    assert result["file_write_errors"] == ["Permission denied"]
    assert result["file_write_results"][1]["status"] == "failed"


@patch("src.agent.nodes.file_writer_node.FileWriterService")
def test_file_writer_node_handles_failed_write(
    mock_service_class,
):
    mock_service = mock_service_class.return_value

    mock_service.write_project_files.return_value = FileWriterOutput(
        project_path="C:/projects/employee-management",
        write_status="failed",
        total_files=2,
        successful_files=0,
        failed_files=2,
        file_results=[],
        write_errors=["Unable to create project directory"],
    )

    result = file_writer_node(valid_state())

    assert result["file_write_status"] == "failed"
    assert result["file_write_errors"] == [
        "Unable to create project directory"
    ]
