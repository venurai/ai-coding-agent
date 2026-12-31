
import importlib

planner_graph_module = importlib.import_module(
    "src.agent.graphs.planner_graph"
)

from src.agent.graphs.planner_graph import build_planner_graph


def configure_successful_workflow(monkeypatch):
    """Mock LLM-dependent nodes while keeping the real File Writer."""

    monkeypatch.setattr(
        planner_graph_module,
        "planner_node",
        lambda state: {},
    )

    monkeypatch.setattr(
        planner_graph_module,
        "planner_validation_node",
        lambda state: {
            "planner_approved": True,
            "planner_validation_status": "valid",
            "planner_validation_errors": [],
        },
    )

    monkeypatch.setattr(
        planner_graph_module,
        "architect_node",
        lambda state: {
            "architecture": {
                "architecture_style": "layered",
            }
        },
    )

    monkeypatch.setattr(
        planner_graph_module,
        "architecture_validation_node",
        lambda state: {
            "architecture_approved": True,
            "architecture_validation_status": "valid",
            "architecture_validation_errors": [],
        },
    )

    monkeypatch.setattr(
        planner_graph_module,
        "code_generator_node",
        lambda state: {
            "generated_files": [
                {
                    "file_path": "README.md",
                    "content": "# Employee Management API",
                },
                {
                    "file_path": "src/main/java/com/example/Application.java",
                    "content": (
                        "package com.example;\n\n"
                        "public class Application {\n"
                        "    public static void main(String[] args) {}\n"
                        "}\n"
                    ),
                },
            ],
            "generation_status": "completed",
            "generation_errors": [],
        },
    )

    monkeypatch.setattr(
        planner_graph_module,
        "code_generation_validation_node",
        lambda state: {
            "code_generation_approved": True,
            "code_generation_validation_status": "valid",
            "code_generation_validation_errors": [],
        },
    )


def test_complete_workflow_writes_project_files(
    monkeypatch,
    tmp_path,
):
    configure_successful_workflow(monkeypatch)

    project_path = tmp_path / "employee-management"

    graph = build_planner_graph()

    result = graph.invoke(
        {
            "user_request": "Build an employee management API",
            "project_name": "employee-management",
            "project_path": str(project_path),
            "project_destination_approved": True,
            "project_destination_status": "valid",
            "project_parent_directory": str(tmp_path),
        }
    )

    # Verify workflow approval
    assert result["planner_approved"] is True
    assert result["architecture_approved"] is True
    assert result["code_generation_approved"] is True

    # Verify File Writer execution
    assert result["file_write_status"] == "completed"

    # Verify actual filesystem output
    assert project_path.exists()
    assert project_path.is_dir()

    readme = project_path / "README.md"
    application = (
        project_path
        / "src"
        / "main"
        / "java"
        / "com"
        / "example"
        / "Application.java"
    )

    assert readme.exists()
    assert application.exists()

    assert readme.read_text(encoding="utf-8") == (
        "# Employee Management API"
    )

    assert "public class Application" in (
        application.read_text(encoding="utf-8")
    )


def test_planner_rejection_skips_file_writer(
    monkeypatch,
    tmp_path,
):
    file_writer_called = []

    configure_successful_workflow(monkeypatch)

    monkeypatch.setattr(
        planner_graph_module,
        "planner_validation_node",
        lambda state: {
            "planner_approved": False,
            "planner_validation_status": "invalid",
            "planner_validation_errors": ["Invalid request"],
        },
    )

    monkeypatch.setattr(
        planner_graph_module,
        "file_writer_node",
        lambda state: file_writer_called.append(True),
    )

    project_path = tmp_path / "employee-management"

    graph = build_planner_graph()

    result = graph.invoke({
        "user_request": "Build an employee API",
        "project_path": str(project_path),
        "project_destination_approved": True,
        "project_destination_status": "valid",
        "project_parent_directory": str(tmp_path),
    })

    assert result["planner_approved"] is False
    assert file_writer_called == []
    assert not project_path.exists()
    assert "file_write_status" not in result


def test_architecture_rejection_skips_file_writer(
    monkeypatch,
    tmp_path,
):
    file_writer_called = []

    configure_successful_workflow(monkeypatch)

    monkeypatch.setattr(
        planner_graph_module,
        "architecture_validation_node",
        lambda state: {
            "architecture_approved": False,
            "architecture_validation_status": "invalid",
            "architecture_validation_errors": [
                "Invalid architecture",
            ],
        },
    )

    monkeypatch.setattr(
        planner_graph_module,
        "file_writer_node",
        lambda state: file_writer_called.append(True),
    )

    project_path = tmp_path / "employee-management"

    graph = build_planner_graph()

    result = graph.invoke({
        "user_request": "Build an employee API",
        "project_path": str(project_path),
        "project_destination_approved": True,
        "project_destination_status": "valid",
        "project_parent_directory": str(tmp_path),
    })

    assert result["architecture_approved"] is False
    assert file_writer_called == []
    assert not project_path.exists()
    assert "file_write_status" not in result


def test_code_generation_rejection_skips_file_writer(
    monkeypatch,
    tmp_path,
):
    file_writer_called = []

    configure_successful_workflow(monkeypatch)

    monkeypatch.setattr(
        planner_graph_module,
        "code_generation_validation_node",
        lambda state: {
            "code_generation_approved": False,
            "code_generation_validation_status": "invalid",
            "code_generation_validation_errors": [
                "Invalid generated files",
            ],
        },
    )

    monkeypatch.setattr(
        planner_graph_module,
        "file_writer_node",
        lambda state: file_writer_called.append(True),
    )

    project_path = tmp_path / "employee-management"

    graph = build_planner_graph()

    result = graph.invoke({
        "user_request": "Build an employee API",
        "project_path": str(project_path),
        "project_destination_approved": True,
        "project_destination_status": "valid",
        "project_parent_directory": str(tmp_path),
    })

    assert result["code_generation_approved"] is False
    assert file_writer_called == []
    assert not project_path.exists()
    assert "file_write_status" not in result

def test_invalid_file_collection_does_not_create_project_directory(
    monkeypatch,
    tmp_path,
):
    configure_successful_workflow(monkeypatch)

    # Replace generated files with an unsafe path.
    monkeypatch.setattr(
        planner_graph_module,
        "code_generator_node",
        lambda state: {
            "generated_files": [
                {
                    "file_path": "README.md",
                    "content": "# Employee Management",
                },
                {
                    "file_path": "../outside.txt",
                    "content": "This file must not be written.",
                },
            ],
            "generation_status": "completed",
            "generation_errors": [],
        },
    )

    project_path = tmp_path / "employee-management"

    graph = build_planner_graph()

    result = graph.invoke({
        "user_request": "Build an employee management API",
        "project_name": "employee-management",
        "project_path": str(project_path),
        "project_destination_approved": True,
        "project_destination_status": "valid",
        "project_parent_directory": str(tmp_path),
    })

    # Upstream code-generation validation is mocked as approved.
    assert result["code_generation_approved"] is True

    # File Writer's own validation must reject the unsafe path.
    assert result["file_write_status"] == "failed"
    assert result["file_write_errors"]

    # No project directory or files should have been created.
    assert not project_path.exists()
    assert not (tmp_path / "outside.txt").exists()





def test_partial_file_writing_through_graph(
    monkeypatch,
    tmp_path,
):
    configure_successful_workflow(monkeypatch)

    project_path = tmp_path / "employee-management"

    monkeypatch.setattr(
        planner_graph_module,
        "code_generator_node",
        lambda state: {
            "generated_files": [
                {
                    "file_path": "README.md",
                    "content": "# Employee Management API",
                },
                {
                    "file_path": "src/main/java/Application.java",
                    "content": "public class Application {}",
                },
                {
                    "file_path": "src/main/java/Invalid.java",
                    "content": "public class Invalid {}",
                },
            ],
            "generation_status": "completed",
            "generation_errors": [],
        },
    )

    from src.services.filesystem_service import FilesystemService

    original_write_file = FilesystemService.write_file

    def controlled_write_file(
        self,
        project_directory,
        relative_path,
        content,
    ):
        # Simulate failure only for the third file.
        if relative_path == "src/main/java/Invalid.java":
            raise OSError("Simulated disk write failure")

        # Use the real filesystem implementation for other files.
        return original_write_file(
            self,
            project_directory=project_directory,
            relative_path=relative_path,
            content=content,
        )

    monkeypatch.setattr(
        FilesystemService,
        "write_file",
        controlled_write_file,
    )

    graph = build_planner_graph()

    result = graph.invoke({
        "user_request": "Build an employee management API",
        "project_name": "employee-management",
        "project_path": str(project_path),
        "project_destination_approved": True,
        "project_destination_status": "valid",
        "project_parent_directory": str(tmp_path),
    })

    # Verify overall partial status.
    assert result["file_write_status"] == "partial"

    # Verify first file was written.
    readme = project_path / "README.md"

    assert readme.exists()
    assert readme.read_text(encoding="utf-8") == (
        "# Employee Management API"
    )

    # Verify second file was written.
    application = (
        project_path
        / "src"
        / "main"
        / "java"
        / "Application.java"
    )

    assert application.exists()
    assert application.read_text(encoding="utf-8") == (
        "public class Application {}"
    )

    # Verify third file failed.
    invalid_file = (
        project_path
        / "src"
        / "main"
        / "java"
        / "Invalid.java"
    )

    assert not invalid_file.exists()

    # Verify file-level results.
    file_results = result["file_write_results"]

    assert len(file_results) == 3

    assert file_results[0]["status"] == "written"
    assert file_results[1]["status"] == "written"
    assert file_results[2]["status"] == "failed"

    assert "Simulated disk write failure" in (
        file_results[2]["error"]
    )

    # Verify summary errors.
    assert len(result["file_write_errors"]) == 1




