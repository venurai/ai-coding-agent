from src.agent.routers.planner_router import (
    route_after_validation,
)


def test_route_after_validation_approved():
    state = {
        "user_request": "Create employee API",
        "planner_approved": True,
    }

    assert route_after_validation(state) == "approved"


def test_route_after_validation_rejected():
    state = {
        "user_request": "Create employee API",
        "planner_approved": False,
    }

    assert route_after_validation(state) == "rejected"


def test_route_after_validation_defaults_to_rejected():
    state = {
        "user_request": "Create employee API",
    }

    assert route_after_validation(state) == "rejected"