
from typing import Any
from typing_extensions import TypedDict, NotRequired


class CodingAgentState(TypedDict):

    # --------------------------------
    # 1. User Request and Project Info
    # --------------------------------

    user_request: str

    project_name: NotRequired[str]
    project_overview: NotRequired[str]
    language: NotRequired[str]
    framework: NotRequired[str]
    build_tool: NotRequired[str]

    # --------------------------------
    # 2. Requirements and Planning
    # --------------------------------

    requirements: NotRequired[dict[str, Any]]

    # Architect output
    architecture: NotRequired[dict[str, Any]]
    architecture_validation_status: NotRequired[str]
    architecture_validation_errors: NotRequired[list[str]]
    architecture_approved: NotRequired[bool]

    implementation_plan: NotRequired[list[dict[str, Any]]]

    # --------------------------------
    # 3. Code Generation
    # --------------------------------

    project_directory: NotRequired[str]

    # Code Generator state
    # Code generation validation
    code_generation_validation_status: NotRequired[str]
    code_generation_validation_errors: NotRequired[list[str]]
    code_generation_approved: NotRequired[bool]
    # Code Generator output
    generated_files: NotRequired[list[dict[str, Any]]]
    generation_status: NotRequired[str]
    generation_errors: NotRequired[list[str]]
    generation_summary: NotRequired[str]

    current_task: NotRequired[dict[str, Any]]

    completed_tasks: NotRequired[list[str]]

    remaining_tasks: NotRequired[list[dict[str, Any]]]

    # --------------------------------
    # 4. Code Review
    # --------------------------------

    review_status: NotRequired[str]

    review_feedback: NotRequired[list[str]]

    review_attempts: NotRequired[int]

    # --------------------------------
    # 5. Build and Test Execution
    # --------------------------------

    build_status: NotRequired[str]

    test_status: NotRequired[str]

    execution_errors: NotRequired[list[str]]

    test_report: NotRequired[dict[str, Any]]

    # --------------------------------
    # 6. Workflow Control
    # --------------------------------

    retry_count: NotRequired[int]

    max_retries: NotRequired[int]

    workflow_status: NotRequired[str]

    final_summary: NotRequired[str]

    # Planner validation
    planner_validation_status: NotRequired[str]
    planner_validation_errors: NotRequired[list[str]]
    planner_approved: NotRequired[bool]

    # User-selected destination
    project_parent_directory: NotRequired[str]

    # Final path: parent_directory / project_name
    project_path: NotRequired[str]

    # Destination validation result
    project_destination_status: NotRequired[str]
    project_destination_errors: NotRequired[list[str]]
    project_destination_approved: NotRequired[bool]

    # --------------------------------
    # 7. File Writing
    # --------------------------------

    file_write_status: NotRequired[str]
    file_write_errors: NotRequired[list[str]]
    file_write_results: NotRequired[list[dict[str, Any]]]
    file_write_summary: NotRequired[str]


        