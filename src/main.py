
from src.cli.planner_cli import (
    display_plan,
    run_planner,
    display_validation_result,
    display_architecture,
    display_architecture_validation_result,
    display_generated_files,
    display_generation_summary,
    display_code_generation_validation,
    display_file_writer_result,
)


def main() -> None:
    user_request = input("\nWhat application would you like to build? ")

    if not user_request.strip():
        print("Project request cannot be empty.")
        return

    parent_directory = input("\nEnter the parent directory for your generated project: ").strip()

    if not parent_directory:
        print("Parent directory cannot be empty.")
        return

    print("\nGenerating your project plan...")

    result = run_planner(
    user_request=user_request,
    parent_directory=parent_directory,
)

    # Step 1: Validate Planner output
    display_validation_result(result)

    if not result.get("planner_approved", False):
        print("\nPlanner execution stopped.")
        return

    # Step 2: Display approved Planner output
    display_plan(result)

    # Step 3: Display architecture
    architecture = result.get("architecture")

    if not architecture:
        print("\nPlanner execution completed.")
        return

    display_architecture(architecture)
    display_architecture_validation_result(result)

    # Step 4: Check architecture approval
    if not result.get("architecture_approved", False):
        print("\nArchitecture validation failed.")
        print("The architecture needs correction before code generation.")
        return

    # Step 5: Display generated files
    generated_files = result.get("generated_files", [])

    if generated_files:
        display_generated_files(generated_files)

    # Step 6: Display code generation summary
    display_generation_summary(
        generation_status=result.get("generation_status", "unknown"),
        generation_summary=result.get("generation_summary", ""),
        generation_errors=result.get("generation_errors", []),
    )

    # Step 7: Display code generation validation
    display_code_generation_validation(
        validation_status=result.get(
            "code_generation_validation_status",
            "unknown",
        ),
        validation_errors=result.get(
            "code_generation_validation_errors",
            [],
        ),
        approved=result.get("code_generation_approved", False),
    )

    if not result.get("code_generation_approved", False):
        print("\nCode generation validation failed.")
        return

    # Step 8: Display File Writer results
    if "file_write_status" in result:
        display_file_writer_result(result)
    else:
        print("\nFile Writer was not executed.")

    print("\nProject generation workflow completed.")


if __name__ == "__main__":
    main()
