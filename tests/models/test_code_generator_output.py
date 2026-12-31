
import pytest
from pydantic import ValidationError

from src.models.code_generator_output import (
    CodeGeneratorOutput,
    GeneratedFile,
)


# ---------------------------------------------------------
# GeneratedFile
# ---------------------------------------------------------

def test_generated_file_with_valid_data():
    generated_file = GeneratedFile(
        file_path="src/main/java/com/example/Employee.java",
        file_name="Employee.java",
        file_type="java",
        content="public class Employee {}",
        description="Employee entity class",
        task_id=1,
    )

    assert generated_file.file_path == (
        "src/main/java/com/example/Employee.java"
    )
    assert generated_file.file_name == "Employee.java"
    assert generated_file.file_type == "java"
    assert generated_file.content == "public class Employee {}"
    assert generated_file.description == "Employee entity class"
    assert generated_file.task_id == 1


def test_generated_file_missing_file_path():
    with pytest.raises(ValidationError):
        GeneratedFile(
            file_name="Employee.java",
            file_type="java",
            content="public class Employee {}",
            description="Employee entity class",
        )


def test_generated_file_rejects_empty_file_path():
    with pytest.raises(ValidationError):
        GeneratedFile(
            file_path="",
            file_name="Employee.java",
            file_type="java",
            content="public class Employee {}",
            description="Employee entity class",
        )


def test_generated_file_rejects_empty_content():
    with pytest.raises(ValidationError):
        GeneratedFile(
            file_path="src/main/java/Employee.java",
            file_name="Employee.java",
            file_type="java",
            content="",
            description="Employee entity class",
        )


def test_generated_file_missing_description():
    with pytest.raises(ValidationError):
        GeneratedFile(
            file_path="src/main/java/Employee.java",
            file_name="Employee.java",
            file_type="java",
            content="public class Employee {}",
        )


def test_generated_file_task_id_is_optional():
    generated_file = GeneratedFile(
        file_path="pom.xml",
        file_name="pom.xml",
        file_type="xml",
        content="<project></project>",
        description="Maven project configuration",
    )

    assert generated_file.task_id is None


# ---------------------------------------------------------
# CodeGeneratorOutput
# ---------------------------------------------------------

def test_code_generator_output_with_valid_data():
    generated_file = GeneratedFile(
        file_path="src/main/java/Employee.java",
        file_name="Employee.java",
        file_type="java",
        content="public class Employee {}",
        description="Employee entity class",
        task_id=1,
    )

    output = CodeGeneratorOutput(
        generated_files=[generated_file],
        generation_status="completed",
        generation_errors=[],
        generation_summary="Generated Employee entity.",
    )

    assert len(output.generated_files) == 1
    assert output.generated_files[0].file_name == "Employee.java"
    assert output.generation_status == "completed"
    assert output.generation_errors == []
    assert output.generation_summary == "Generated Employee entity."


def test_code_generator_output_rejects_empty_generated_files():
    with pytest.raises(ValidationError):
        CodeGeneratorOutput(
            generated_files=[],
            generation_status="completed",
            generation_summary="No files generated.",
        )


def test_code_generator_output_rejects_invalid_generation_status():
    generated_file = GeneratedFile(
        file_path="src/main/java/Employee.java",
        file_name="Employee.java",
        file_type="java",
        content="public class Employee {}",
        description="Employee entity class",
    )

    with pytest.raises(ValidationError):
        CodeGeneratorOutput(
            generated_files=[generated_file],
            generation_status="success",
            generation_summary="Generated Employee entity.",
        )


def test_code_generator_output_requires_generation_summary():
    generated_file = GeneratedFile(
        file_path="src/main/java/Employee.java",
        file_name="Employee.java",
        file_type="java",
        content="public class Employee {}",
        description="Employee entity class",
    )

    with pytest.raises(ValidationError):
        CodeGeneratorOutput(
            generated_files=[generated_file],
            generation_status="completed",
        )


def test_code_generator_output_generation_errors_default_to_empty_list():
    generated_file = GeneratedFile(
        file_path="src/main/java/Employee.java",
        file_name="Employee.java",
        file_type="java",
        content="public class Employee {}",
        description="Employee entity class",
    )

    output = CodeGeneratorOutput(
        generated_files=[generated_file],
        generation_status="partial",
        generation_summary="Generated some application files.",
    )

    assert output.generation_errors == []


def test_code_generator_output_accepts_all_valid_statuses():
    generated_file = GeneratedFile(
        file_path="pom.xml",
        file_name="pom.xml",
        file_type="xml",
        content="<project></project>",
        description="Maven configuration",
    )

    for status in ["completed", "failed", "partial"]:
        output = CodeGeneratorOutput(
            generated_files=[generated_file],
            generation_status=status,
            generation_summary="Generation result.",
        )

        assert output.generation_status == status


