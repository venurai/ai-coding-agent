
from src.cli.planner_cli import (
    display_generated_files,
    display_generation_summary,
    display_code_generation_validation,
)


def test_display_generated_files(capsys):
    generated_files = [
        {
            "file_path": "pom.xml",
            "file_name": "pom.xml",
            "file_type": "xml",
            "content": "<project></project>",
            "description": "Maven configuration",
        },
        {
            "file_path": "src/main/java/Employee.java",
            "file_name": "Employee.java",
            "file_type": "java",
            "content": "public class Employee {}",
            "description": "Employee entity",
        },
    ]

    display_generated_files(generated_files)

    captured = capsys.readouterr()

    assert "CODE GENERATION RESULTS" in captured.out
    assert "Total Files Generated: 2" in captured.out
    assert "pom.xml" in captured.out
    assert "src/main/java/Employee.java" in captured.out


def test_display_generation_summary(capsys):
    display_generation_summary(
        generation_status="completed",
        generation_summary="Generated Spring Boot employee API.",
        generation_errors=[],
    )

    captured = capsys.readouterr()

    assert "completed" in captured.out
    assert "Generated Spring Boot employee API." in captured.out


def test_display_generation_summary_with_errors(capsys):
    display_generation_summary(
        generation_status="partial",
        generation_summary="Some files could not be generated.",
        generation_errors=[
            "Failed to generate EmployeeController.java",
            "Failed to generate EmployeeService.java",
        ],
    )

    captured = capsys.readouterr()

    assert "partial" in captured.out
    assert "Generation Errors:" in captured.out
    assert "Failed to generate EmployeeController.java" in captured.out
    assert "Failed to generate EmployeeService.java" in captured.out


def test_display_code_generation_validation_approved(capsys):
    display_code_generation_validation(
        validation_status="passed",
        validation_errors=[],
        approved=True,
    )

    captured = capsys.readouterr()

    assert "CODE VALIDATION RESULTS" in captured.out
    assert "Validation Status: passed" in captured.out
    assert "Code Generation Approved: YES" in captured.out


def test_display_code_generation_validation_rejected(capsys):
    display_code_generation_validation(
        validation_status="failed",
        validation_errors=[
            "Missing pom.xml",
            "Invalid Java package declaration",
        ],
        approved=False,
    )

    captured = capsys.readouterr()

    assert "Validation Status: failed" in captured.out
    assert "Code Generation Approved: NO" in captured.out
    assert "Missing pom.xml" in captured.out
    assert "Invalid Java package declaration" in captured.out
