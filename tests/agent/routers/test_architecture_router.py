from src.agent.routers.architecture_router import (
    route_after_architecture_validation,
)


def test_route_to_approved():
    state = {
        "architecture_approved": True,
    }

    result = route_after_architecture_validation(state)

    assert result == "approved"


def test_route_to_rejected():
    state = {
        "architecture_approved": False,
    }

    result = route_after_architecture_validation(state)

    assert result == "rejected"


def test_route_rejects_when_approval_is_missing():
    state = {}

    result = route_after_architecture_validation(state)

    assert result == "rejected"