from src import main as main_module


def test_main_rejects_empty_request(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "")

    main_module.main()

    output = capsys.readouterr().out

    assert "Project request cannot be empty" in output


def test_main_executes_planner(monkeypatch, capsys):
    expected_result = {
    "project_name": "employee-management",
    "project_overview": "Employee management REST API",
    "language": "java",
    "framework": "spring-boot",
    "build_tool": "maven",
    "requirements": {
        "functional_requirements": [],
        "non_functional_requirements": [],
    },
    "implementation_plan": [],
    "workflow_status": "planning_completed",

    # Planner validation fields
    "planner_validation_status": "valid",
    "planner_validation_errors": [],
    "planner_approved": True,
}

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Create an employee management API",
    )

    monkeypatch.setattr(
        main_module,
        "run_planner",
        lambda user_request, parent_directory: expected_result,
    )

    monkeypatch.setattr(
        main_module,
        "display_plan",
        lambda result: print("Plan displayed"),
    )

    main_module.main()

    output = capsys.readouterr().out

    assert "Generating your project plan" in output
    assert "Plan displayed" in output

def test_main_displays_plan_when_validation_passes(monkeypatch, capsys):
    result = {
        "planner_validation_status": "valid",
        "planner_approved": True,
        "planner_validation_errors": [],
        "project_name": "employee-management",
    }

    displayed = []

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Create employee management API",
    )

    monkeypatch.setattr(
        main_module,
        "run_planner",
        lambda user_request, parent_directory: result,
    )

    monkeypatch.setattr(
        main_module,
        "display_validation_result",
        lambda result: print("Validation displayed"),
    )

    monkeypatch.setattr(
        main_module,
        "display_plan",
        lambda result: displayed.append(result),
    )

    main_module.main()

    assert len(displayed) == 1
    assert displayed[0]["project_name"] == "employee-management"


def test_main_does_not_display_plan_when_validation_fails(
    monkeypatch,
    capsys,
):
    result = {
        "planner_validation_status": "invalid",
        "planner_approved": False,
        "planner_validation_errors": [
            "Project overview cannot be empty."
        ],
    }

    displayed = []

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "Create employee management API",
    )

    monkeypatch.setattr(
        main_module,
        "run_planner",
        lambda user_request, parent_directory: result,
    )

    monkeypatch.setattr(
        main_module,
        "display_validation_result",
        lambda result: print("Validation displayed"),
    )

    monkeypatch.setattr(
        main_module,
        "display_plan",
        lambda result: displayed.append(result),
    )

    main_module.main()

    output = capsys.readouterr().out

    assert displayed == []
    assert "Planner execution stopped." in output