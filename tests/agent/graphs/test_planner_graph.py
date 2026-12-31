
import importlib


planner_graph_module = importlib.import_module(
    "src.agent.graphs.planner_graph"
)

from src.agent.graphs.planner_graph import build_planner_graph


# --------------------------------------------------
# Planner and Architect workflow tests
# --------------------------------------------------


def test_planner_approved_routes_to_architect(monkeypatch):
    architect_called = []

    def fake_planner(state):
        return {}

    def fake_planner_validation(state):
        return {
            "planner_approved": True,
            "planner_validation_status": "valid",
        }

    def fake_architect(state):
        architect_called.append(True)
        return {
            "architecture": {
                "architecture_style": "layered",
            }
        }

    def fake_architecture_validation(state):
        return {
            "architecture_approved": False,
            "architecture_validation_status": "invalid",
            "architecture_validation_errors": [
                "Test stops after Architect."
            ],
        }

    monkeypatch.setattr(
        planner_graph_module,
        "planner_node",
        fake_planner,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "planner_validation_node",
        fake_planner_validation,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "architect_node",
        fake_architect,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "architecture_validation_node",
        fake_architecture_validation,
    )

    graph = build_planner_graph()

    result = graph.invoke(
        {"user_request": "Build an employee API"}
    )

    assert architect_called
    assert result["planner_approved"] is True
    assert "architecture" in result


def test_planner_rejected_does_not_call_architect(monkeypatch):
    def fake_planner(state):
        return {}

    def fake_planner_validation(state):
        return {"planner_approved": False}

    def fake_architect(state):
        raise AssertionError(
            "Architect must not execute when Planner is rejected."
        )

    monkeypatch.setattr(
        planner_graph_module,
        "planner_node",
        fake_planner,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "planner_validation_node",
        fake_planner_validation,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "architect_node",
        fake_architect,
    )

    graph = build_planner_graph()

    result = graph.invoke(
        {"user_request": "Build an employee API"}
    )

    assert result["planner_approved"] is False
    assert "architecture" not in result


def test_invalid_architecture_is_preserved_in_final_state(
    monkeypatch,
):
    def fake_planner(state):
        return {}

    def fake_planner_validation(state):
        return {"planner_approved": True}

    def fake_architect(state):
        return {
            "architecture": {
                "architecture_style": "",
            }
        }

    def fake_architecture_validation(state):
        return {
            "architecture_validation_status": "invalid",
            "architecture_validation_errors": [
                "Architecture style cannot be empty."
            ],
            "architecture_approved": False,
        }

    monkeypatch.setattr(
        planner_graph_module,
        "planner_node",
        fake_planner,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "planner_validation_node",
        fake_planner_validation,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "architect_node",
        fake_architect,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "architecture_validation_node",
        fake_architecture_validation,
    )

    graph = build_planner_graph()

    result = graph.invoke(
        {"user_request": "Build an employee API"}
    )

    assert result["architecture_approved"] is False
    assert result["architecture_validation_status"] == "invalid"
    assert result["architecture_validation_errors"] == [
        "Architecture style cannot be empty."
    ]


# --------------------------------------------------
# Code Generator graph tests
# --------------------------------------------------


def test_graph_contains_code_generator_nodes():
    graph = build_planner_graph()

    assert "code_generator" in graph.nodes
    assert "code_generation_validation" in graph.nodes


def test_graph_contains_existing_workflow_nodes():
    graph = build_planner_graph()

    assert "planner" in graph.nodes
    assert "planner_validation" in graph.nodes
    assert "architect" in graph.nodes
    assert "architecture_validation" in graph.nodes


# --------------------------------------------------
# File Writer graph integration tests
# --------------------------------------------------


def test_graph_contains_file_writer_node():
    graph = build_planner_graph()

    assert "file_writer" in graph.nodes


def test_approved_code_generation_invokes_file_writer(
    monkeypatch,
    tmp_path,
):
    file_writer_called = []

    def fake_planner(state):
        return {
        "project_name": "employee-management",
    }

    def fake_planner_validation(state):
        return {
            "planner_approved": True,
        }

    def fake_architect(state):
        return {
            "architecture": {
                "architecture_style": "layered",
            }
        }

    def fake_architecture_validation(state):
        return {
            "architecture_approved": True,
        }

    def fake_code_generator(state):
        return {
            "generated_files": [
                {
                    "file_path": "README.md",
                    "content": "# Employee API",
                }
            ],
            "generation_status": "completed",
        }

    def fake_code_generation_validation(state):
        return {
            "code_generation_approved": True,
            "code_generation_validation_status": "valid",
            "code_generation_validation_errors": [],
        }

    def fake_file_writer(state):
        file_writer_called.append(True)

        return {
            "file_write_status": "completed",
            "file_write_errors": [],
            "file_write_summary": "Successfully written: 1",
        }

    monkeypatch.setattr(
        planner_graph_module,
        "planner_node",
        fake_planner,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "planner_validation_node",
        fake_planner_validation,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "architect_node",
        fake_architect,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "architecture_validation_node",
        fake_architecture_validation,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "code_generator_node",
        fake_code_generator,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "code_generation_validation_node",
        fake_code_generation_validation,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "file_writer_node",
        fake_file_writer,
    )

    graph = build_planner_graph()

    result = graph.invoke(
        {"user_request": "Build an employee API",
         "project_parent_directory": str(tmp_path),
         },
        
    )

    assert file_writer_called
    assert result["code_generation_approved"] is True
    assert result["file_write_status"] == "completed"
    assert result["file_write_errors"] == []


def test_rejected_code_generation_does_not_invoke_file_writer(
    monkeypatch,
):
    def fake_planner(state):
        return {}

    def fake_planner_validation(state):
        return {
            "planner_approved": True,
        }

    def fake_architect(state):
        return {
            "architecture": {
                "architecture_style": "layered",
            }
        }

    def fake_architecture_validation(state):
        return {
            "architecture_approved": True,
        }

    def fake_code_generator(state):
        return {
            "generated_files": [],
            "generation_status": "completed",
        }

    def fake_code_generation_validation(state):
        return {
            "code_generation_approved": False,
            "code_generation_validation_status": "invalid",
            "code_generation_validation_errors": [
                "Generated files are invalid."
            ],
        }

    def fake_file_writer(state):
        raise AssertionError(
            "File Writer must not execute when code generation is rejected."
        )

    monkeypatch.setattr(
        planner_graph_module,
        "planner_node",
        fake_planner,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "planner_validation_node",
        fake_planner_validation,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "architect_node",
        fake_architect,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "architecture_validation_node",
        fake_architecture_validation,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "code_generator_node",
        fake_code_generator,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "code_generation_validation_node",
        fake_code_generation_validation,
    )
    monkeypatch.setattr(
        planner_graph_module,
        "file_writer_node",
        fake_file_writer,
    )

    graph = build_planner_graph()

    result = graph.invoke(
        {"user_request": "Build an employee API"}
    )

    assert result["code_generation_approved"] is False
    assert result["code_generation_validation_status"] == "invalid"
    assert "file_write_status" not in result
