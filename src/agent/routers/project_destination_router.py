def route_after_project_destination(state: dict) -> str:
    if (
        state.get("project_destination_status") == "valid"
        and state.get("project_destination_approved", False)
        and state.get("project_path")
    ):
        return "approved"

    return "rejected"