from src.models.planner_output import PlannerOutput
from src.services import planner_service


def test_generate_plan_returns_planner_output(monkeypatch):

    expected_result = PlannerOutput(
        project_name="employee-management",
        project_overview="Employee management API",
        language="java",
        framework="spring-boot",
        build_tool="maven",
        functional_requirements=[
            "Create employee",
        ],
        non_functional_requirements=[
            "Secure REST APIs",
        ],
        business_rules=[
            "Employee email must be unique",
        ],
        assumptions=[],
        open_questions=[],
        implementation_plan=[],
    )

    class FakePlannerChain:

        def invoke(self, inputs):
            assert inputs["user_request"] == (
                "Create employee management API"
            )
            return expected_result

    monkeypatch.setattr(
        planner_service,
        "get_planner_chain",
        lambda: FakePlannerChain(),
    )

    result = planner_service.generate_plan(
        "Create employee management API"
    )

    assert isinstance(result, PlannerOutput)
    assert result.project_name == "employee-management"