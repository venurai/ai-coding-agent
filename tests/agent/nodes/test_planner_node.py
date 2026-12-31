from src.agent.nodes import planner_node as planner_node_module
from src.agent.nodes.planner_node import planner_node
from src.models.planner_output import (
    ImplementationTask,
    PlannerOutput,
)


def create_planner_output():

    return PlannerOutput(
        project_name="employee-management",
        project_overview="Employee management REST API",
        language="java",
        framework="spring-boot",
        build_tool="maven",
        functional_requirements=[
            "Create employee",
            "Update employee",
        ],
        non_functional_requirements=[
            "Secure REST APIs",
        ],
        business_rules=[
            "Employee email must be unique",
        ],
        assumptions=[
            "Use a relational database",
        ],
        open_questions=[
            "Which database should be used?",
        ],
        implementation_plan=[
            ImplementationTask(
                task_id=1,
                title="Create Spring Boot project",
                description="Set up the Maven project",
                dependencies=[],
                acceptance_criteria=[
                    "Project builds successfully",
                ],
            ),
            ImplementationTask(
                task_id=2,
                title="Implement employee entity",
                description="Create the employee domain model",
                dependencies=[1],
                acceptance_criteria=[
                    "Employee entity is implemented",
                ],
            ),
        ],
    )


def test_planner_node_calls_planner_service(monkeypatch):

    expected_result = create_planner_output()

    captured = {}

    def fake_generate_plan(user_request):

        captured["user_request"] = user_request

        return expected_result

    monkeypatch.setattr(
        planner_node_module,
        "generate_plan",
        fake_generate_plan,
    )

    state = {
        "user_request": "Create employee management API"
    }

    result = planner_node(state)

    assert captured["user_request"] == (
        "Create employee management API"
    )

    assert result["project_name"] == "employee-management"


def test_planner_node_updates_project_information(monkeypatch):

    monkeypatch.setattr(
        planner_node_module,
        "generate_plan",
        lambda request: create_planner_output(),
    )

    result = planner_node(
        {
            "user_request": "Create employee management API"
        }
    )

    assert result["project_name"] == "employee-management"
    assert result["project_overview"] == (
        "Employee management REST API"
    )
    assert result["language"] == "java"
    assert result["framework"] == "spring-boot"
    assert result["build_tool"] == "maven"


def test_planner_node_updates_requirements(monkeypatch):

    monkeypatch.setattr(
        planner_node_module,
        "generate_plan",
        lambda request: create_planner_output(),
    )

    result = planner_node(
        {
            "user_request": "Create employee management API"
        }
    )

    requirements = result["requirements"]

    assert "Create employee" in (
        requirements["functional_requirements"]
    )

    assert "Secure REST APIs" in (
        requirements["non_functional_requirements"]
    )

    assert "Employee email must be unique" in (
        requirements["business_rules"]
    )


def test_planner_node_updates_implementation_plan(monkeypatch):

    monkeypatch.setattr(
        planner_node_module,
        "generate_plan",
        lambda request: create_planner_output(),
    )

    result = planner_node(
        {
            "user_request": "Create employee management API"
        }
    )

    plan = result["implementation_plan"]

    assert len(plan) == 2
    assert plan[0]["task_id"] == 1
    assert plan[1]["dependencies"] == [1]
    assert isinstance(plan[0], dict)


def test_planner_node_updates_workflow_status(monkeypatch):

    monkeypatch.setattr(
        planner_node_module,
        "generate_plan",
        lambda request: create_planner_output(),
    )

    result = planner_node(
        {
            "user_request": "Create employee management API"
        }
    )

    assert result["workflow_status"] == "planning_completed"