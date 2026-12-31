from typing import Any


def validate_planner_output(
    planner_data: dict[str, Any],
) -> list[str]:
    """
    Validate the planner output.

    Returns a list of validation errors.
    An empty list means the plan is valid.
    """

    errors: list[str] = []

    # Project information validation
    if not planner_data.get("project_name", "").strip():
        errors.append("Project name cannot be empty.")

    if not planner_data.get("project_overview", "").strip():
        errors.append("Project overview cannot be empty.")

    if not planner_data.get("language", "").strip():
        errors.append("Programming language cannot be empty.")

    # Implementation plan validation
    tasks = planner_data.get("implementation_plan", [])

    if not tasks:
        errors.append("Implementation plan must contain at least one task.")
        return errors

    task_ids: list[int] = []

    for task in tasks:

        task_id = task.get("task_id")

        if not isinstance(task_id, int) or isinstance(task_id, bool) or task_id <= 0:
            errors.append(
                f"Invalid task ID: {task_id}. Task IDs must be positive integers."
            )
            continue

        if task_id in task_ids:
            errors.append(f"Duplicate task ID: {task_id}.")

        task_ids.append(task_id)

        if not task.get("title", "").strip():
            errors.append(f"Task {task_id} has an empty title.")

        if not task.get("description", "").strip():
            errors.append(f"Task {task_id} has an empty description.")

        if not task.get("acceptance_criteria"):
            errors.append(
                f"Task {task_id} must contain acceptance criteria."
            )

    # Dependency validation
    known_task_ids = set(task_ids)

    for task in tasks:
        task_id = task.get("task_id")
        dependencies = task.get("dependencies", [])

        if not isinstance(dependencies, list):
            errors.append(
                f"Task {task_id} dependencies must be a list."
            )
            continue

        for dependency_id in dependencies:

            if dependency_id not in known_task_ids:
                errors.append(
                    f"Task {task_id} depends on nonexistent task "
                    f"{dependency_id}."
                )

            elif dependency_id >= task_id:
                errors.append(
                    f"Task {task_id} depends on task {dependency_id}, "
                    "which must appear earlier in the implementation plan."
                )

    return errors