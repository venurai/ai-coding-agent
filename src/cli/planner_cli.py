
from typing import Any

from src.agent.graphs.planner_graph import build_planner_graph


def run_planner(
    user_request: str,
    parent_directory: str,
) -> dict[str, Any]:

    initial_state = {
        "user_request": user_request,
        "project_parent_directory": parent_directory,
        "workflow_status": "planning_started",
    }

    planner_graph = build_planner_graph()
    return planner_graph.invoke(initial_state)


def display_plan(result: dict[str, Any]) -> None:
    print("\n" + "=" * 50)
    print("PROJECT DETAILS")
    print("=" * 50)

    print(f"Project Name: {result.get('project_name', 'N/A')}")
    print(f"Overview: {result.get('project_overview', 'N/A')}")
    print(f"Language: {result.get('language', 'N/A')}")
    print(f"Framework: {result.get('framework', 'N/A')}")
    print(f"Build Tool: {result.get('build_tool', 'N/A')}")

    requirements = result.get("requirements", {})

    print("\nFUNCTIONAL REQUIREMENTS")
    print("-" * 50)
    for requirement in requirements.get("functional_requirements", []):
        print(f"- {requirement}")

    print("\nNON-FUNCTIONAL REQUIREMENTS")
    print("-" * 50)
    for requirement in requirements.get("non_functional_requirements", []):
        print(f"- {requirement}")

    print("\nIMPLEMENTATION PLAN")
    print("-" * 50)

    for task in result.get("implementation_plan", []):
        print(f"\nTask {task.get('task_id')}: {task.get('title')}")
        print(f"Description: {task.get('description')}")
        print(f"Dependencies: {task.get('dependencies', [])}")

        print("Acceptance Criteria:")
        for criterion in task.get("acceptance_criteria", []):
            print(f"  - {criterion}")

    print(f"\nWorkflow Status: {result.get('workflow_status', 'N/A')}")


def display_validation_result(result: dict[str, Any]) -> None:
    print("\n" + "=" * 50)
    print("PLANNER VALIDATION")
    print("=" * 50)

    status = result.get("planner_validation_status", "not_run")
    approved = result.get("planner_approved", False)
    errors = result.get("planner_validation_errors", [])

    print(f"Validation Status: {status.upper()}")
    print(f"Planner Approved: {'YES' if approved else 'NO'}")

    if errors:
        print("\nValidation Errors:")
        for error in errors:
            print(f"- {error}")
    else:
        print("No validation errors found.")


def display_architecture(architecture: dict[str, Any]) -> None:
    print("\n" + "=" * 50)
    print("ARCHITECTURE DESIGN")
    print("=" * 50)

    print(f"\nArchitecture Style: {architecture.get('architecture_style', 'N/A')}")

    print("\nARCHITECTURE OVERVIEW")
    print("-" * 50)
    print(architecture.get("architecture_overview", "N/A"))

    print("\nCOMPONENTS")
    print("-" * 50)

    for index, component in enumerate(architecture.get("components", []), start=1):
        print(f"\n{index}. {component.get('name', 'N/A')}")
        print(f"   Package: {component.get('package_name', 'N/A')}")
        print(f"   Responsibility: {component.get('responsibility', 'N/A')}")

    print("\nPACKAGE STRUCTURE")
    print("-" * 50)
    for package in architecture.get("package_structure", []):
        print(f"- {package}")

    print("\nAPI DESIGN")
    print("-" * 50)

    api_design = architecture.get("api_design", [])
    if not api_design:
        print("No API endpoints defined.")

    for endpoint in api_design:
        print(f"{endpoint.get('method', 'N/A')} {endpoint.get('path', 'N/A')}")
        print(f"  Description: {endpoint.get('description', 'N/A')}")
        print(f"  Request: {endpoint.get('request_model') or 'N/A'}")
        print(f"  Response: {endpoint.get('response_model', 'N/A')}")

    print("\nDATA MODELS")
    print("-" * 50)

    data_models = architecture.get("data_models", [])
    if not data_models:
        print("No data models defined.")

    for model in data_models:
        print(f"\n{model.get('name', 'N/A')}")
        print(f"  Fields: {', '.join(model.get('fields', []))}")

        relationships = model.get("relationships", [])
        if relationships:
            print(f"  Relationships: {', '.join(relationships)}")

    _display_architecture_section("DEPENDENCIES", architecture.get("dependencies", []))
    _display_architecture_section("SECURITY DESIGN", architecture.get("security_design", []))
    _display_architecture_section("EXCEPTION HANDLING", architecture.get("exception_handling", []))
    _display_architecture_section("TESTING STRATEGY", architecture.get("testing_strategy", []))
    _display_architecture_section("DESIGN DECISIONS", architecture.get("design_decisions", []))


def _display_architecture_section(title: str, items: list[str]) -> None:
    print(f"\n{title}")
    print("-" * 50)

    if not items:
        print("Not specified.")
        return

    for item in items:
        print(f"- {item}")


def display_architecture_validation_result(state: dict[str, Any]) -> None:
    print("\n" + "=" * 50)
    print("ARCHITECTURE VALIDATION")
    print("=" * 50)

    status = state.get("architecture_validation_status", "not_run")
    print(f"Status: {status.upper()}")

    errors = state.get("architecture_validation_errors", [])
    if errors:
        print("\nValidation Errors:")
        for error in errors:
            print(f"- {error}")
    else:
        print("No validation errors found.")


def main() -> None:
    user_request = input("\nWhat application would you like to build? ")

    if not user_request.strip():
        print("Project request cannot be empty.")
        return

    print("\nGenerating your project plan...")

    result = run_planner(user_request)

    # Step 1: Validate Planner output
    display_validation_result(result)

    if not result.get("planner_approved", False):
        print("\nPlanner execution stopped.")
        return

    # Step 2: Display approved Planner output
    display_plan(result)

    # Step 3: Display architecture when available
    architecture = result.get("architecture")

    if architecture:
        display_architecture(architecture)
        display_architecture_validation_result(result)

        if not result.get("architecture_approved", False):
            print("\nArchitecture validation failed.")
            print("The architecture needs correction before code generation.")
            return

        print("\nArchitecture approved. Ready for the next development stage.")
    else:
        print("\nPlanner execution completed.")


def display_generated_files(generated_files: list[dict]) -> None:
    print("\n========================================")
    print("       CODE GENERATION RESULTS")
    print("========================================")

    print(f"\nTotal Files Generated: {len(generated_files)}")

    for index, file in enumerate(generated_files, start=1):
        print(f"  {index}. {file.get('file_path', 'Unknown')}")


def display_generation_summary(
    generation_status: str,
    generation_summary: str,
    generation_errors: list[str],
) -> None:
    print("\nGeneration Status:", generation_status)
    print("\nGeneration Summary:")
    print(generation_summary)

    if generation_errors:
        print("\nGeneration Errors:")
        for error in generation_errors:
            print(f"  - {error}")


def display_code_generation_validation(
    validation_status: str,
    validation_errors: list[str],
    approved: bool,
) -> None:
    print("\n========================================")
    print("       CODE VALIDATION RESULTS")
    print("========================================")

    print(f"\nValidation Status: {validation_status}")
    print(f"Code Generation Approved: {'YES' if approved else 'NO'}")

    if validation_errors:
        print("\nValidation Errors:")
        for error in validation_errors:
            print(f"  - {error}")


def display_file_writer_result(result: dict[str, Any]) -> None:
    print("\n" + "=" * 50)
    print("FILE WRITER RESULTS")
    print("=" * 50)

    project_path = result.get("project_path", "N/A")
    write_status = result.get("file_write_status", "not_run")
    write_errors = result.get("file_write_errors", [])
    file_results = result.get("file_write_results", [])
    summary = result.get("file_write_summary", "N/A")

    print(f"\nProject Path: {project_path}")
    print(f"Writing Status: {write_status.upper()}")

    print("\nFILE WRITING SUMMARY")
    print("-" * 50)

    print(summary)

    print("\nFILE DETAILS")
    print("-" * 50)

    if not file_results:
        print("No file-writing results available.")

    for file_result in file_results:
        file_path = file_result.get("file_path", "Unknown")
        status = file_result.get("status", "unknown")
        error = file_result.get("error")

        status_label = (
            "SUCCESS" if status == "written" else "FAILED"
        )

        print(f"[{status_label}] {file_path}")

        if error:
            print(f"          Error: {error}")

    if write_errors:
        print("\nFILE WRITING ERRORS")
        print("-" * 50)

        for error in write_errors:
            print(f"- {error}")

    print("\n" + "=" * 50)


