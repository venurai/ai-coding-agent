
import pytest

from src.services.code_generation_validation_service import (
    validate_generated_code,
)


def valid_architecture():
    return {
        "package_structure": [
            "com.example.employee",
            "com.example.employee.entity",
            "com.example.employee.service",
            "com.example.employee.controller",
        ]
    }


def valid_files():
    return [
        {
            "file_path": "pom.xml",
            "file_name": "pom.xml",
            "file_type": "xml",
            "content": "<project></project>",
            "description": "Maven configuration",
        },
        {
            "file_path": (
                "src/main/java/com/example/employee/"
                "entity/Employee.java"
            ),
            "file_name": "Employee.java",
            "file_type": "java",
            "content": (
                "package com.example.employee.entity;\n"
                "public class Employee {}"
            ),
            "description": "Employee entity",
        },
    ]


def test_valid_generated_code_returns_no_errors():
    errors = validate_generated_code(
        valid_files(),
        valid_architecture(),
        "completed",
    )

    assert errors == []


def test_rejects_failed_generation_status():
    errors = validate_generated_code(
        valid_files(),
        valid_architecture(),
        "failed",
    )

    assert any("Generation status" in error for error in errors)


def test_rejects_partial_generation_status():
    errors = validate_generated_code(
        valid_files(),
        valid_architecture(),
        "partial",
    )

    assert any("Generation status" in error for error in errors)


def test_rejects_empty_file_list():
    errors = validate_generated_code(
        [],
        valid_architecture(),
        "completed",
    )

    assert "No generated files were provided." in errors


@pytest.mark.parametrize(
    "file_path",
    [
        "../../secret.txt",
        "C:\\temp\\secret.txt",
        "/var/temp/secret.txt",
    ],
)
def test_rejects_unsafe_paths(file_path):
    files = valid_files()
    files.append(
        {
            "file_path": file_path,
            "file_name": "secret.txt",
            "file_type": "txt",
            "content": "secret",
            "description": "Unsafe file",
        }
    )

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any(
        "Absolute file paths" in error
        or "Windows drive paths" in error
        or "Path traversal" in error
        for error in errors
    )


def test_rejects_duplicate_file_paths():
    files = valid_files()
    files.append(valid_files()[0].copy())

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any("Duplicate file path" in error for error in errors)


def test_rejects_file_name_mismatch():
    files = valid_files()
    files[0]["file_name"] = "application.xml"

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any("File name does not match" in error for error in errors)


def test_rejects_empty_content():
    files = valid_files()
    files[1]["content"] = "   "

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any("content cannot be empty" in error for error in errors)


def test_rejects_unsupported_extension():
    files = valid_files()
    files.append(
        {
            "file_path": "script.exe",
            "file_name": "script.exe",
            "file_type": "exe",
            "content": "binary",
            "description": "Executable",
        }
    )

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any("Unsupported file extension" in error for error in errors)


def test_requires_pom_xml():
    files = valid_files()[1:]

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any("pom.xml is missing" in error for error in errors)


def test_rejects_missing_java_package():
    files = valid_files()
    files[1]["content"] = "public class Employee {}"

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any("package declaration is missing" in error for error in errors)


def test_rejects_unapproved_java_package():
    files = valid_files()
    files[1]["content"] = (
        "package com.unauthorized.employee;\n"
        "public class Employee {}"
    )

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any("not in the approved architecture" in error for error in errors)


def test_rejects_file_type_mismatch():
    files = valid_files()
    files[0]["file_type"] = "java"

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any("does not match extension" in error for error in errors)


def test_accepts_spring_boot_root_package():
    files = valid_files()

    files.append(
        {
            "file_path": (
                "src/main/java/com/example/employee/"
                "EmployeeApplication.java"
            ),
            "file_name": "EmployeeApplication.java",
            "file_type": "java",
            "content": (
                "package com.example.employee;\n"
                "public class EmployeeApplication {}"
            ),
            "description": "Spring Boot application class",
        }
    )

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert errors == []


def test_accepts_subpackage_of_approved_package():
    files = valid_files()

    files.append(
        {
            "file_path": (
                "src/main/java/com/example/employee/"
                "service/impl/EmployeeServiceImpl.java"
            ),
            "file_name": "EmployeeServiceImpl.java",
            "file_type": "java",
            "content": (
                "package com.example.employee.service.impl;\n"
                "public class EmployeeServiceImpl {}"
            ),
            "description": "Employee service implementation",
        }
    )

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert errors == []


def test_rejects_unapproved_subpackage():
    files = valid_files()

    files.append(
        {
            "file_path": (
                "src/main/java/com/example/employee/"
                "unknown/UnknownComponent.java"
            ),
            "file_name": "UnknownComponent.java",
            "file_type": "java",
            "content": (
                "package com.example.employee.unknown;\n"
                "public class UnknownComponent {}"
            ),
            "description": "Unauthorized component",
        }
    )

    errors = validate_generated_code(
        files,
        valid_architecture(),
        "completed",
    )

    assert any(
        "not in the approved architecture" in error
        for error in errors
    )
