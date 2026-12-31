
import pytest

from src.services.filesystem_service import FilesystemService


@pytest.fixture
def filesystem_service():
    return FilesystemService()


@pytest.fixture
def project_directory(tmp_path, filesystem_service):
    project_path = tmp_path / "employee-management"
    return filesystem_service.create_project_directory(project_path)


def test_create_project_directory(
    tmp_path,
    filesystem_service,
):
    project_path = tmp_path / "employee-management"

    result = filesystem_service.create_project_directory(project_path)

    assert result.exists()
    assert result.is_dir()
    assert result == project_path.resolve()


def test_create_project_directory_rejects_existing_directory(
    tmp_path,
    filesystem_service,
):
    project_path = tmp_path / "employee-management"
    project_path.mkdir()

    with pytest.raises(FileExistsError):
        filesystem_service.create_project_directory(project_path)


def test_create_project_directory_rejects_existing_file(
    tmp_path,
    filesystem_service,
):
    project_path = tmp_path / "employee-management"
    project_path.write_text("existing content")

    with pytest.raises(FileExistsError):
        filesystem_service.create_project_directory(project_path)


def test_write_file(
    project_directory,
    filesystem_service,
):
    result = filesystem_service.write_file(
        project_directory,
        "src/main/java/Employee.java",
        "public class Employee {}",
    )

    assert result.exists()
    assert result.read_text(encoding="utf-8") == "public class Employee {}"


def test_write_file_creates_nested_directories(
    project_directory,
    filesystem_service,
):
    filesystem_service.write_file(
        project_directory,
        "src/main/java/com/example/Employee.java",
        "public class Employee {}",
    )

    assert (
        project_directory
        / "src/main/java/com/example/Employee.java"
    ).exists()


def test_write_file_rejects_existing_file(
    project_directory,
    filesystem_service,
):
    filesystem_service.write_file(
        project_directory,
        "README.md",
        "Original content",
    )

    with pytest.raises(FileExistsError):
        filesystem_service.write_file(
            project_directory,
            "README.md",
            "Replacement content",
        )

    assert (
        project_directory / "README.md"
    ).read_text(encoding="utf-8") == "Original content"


@pytest.mark.parametrize(
    "relative_path",
    [
        "../outside.txt",
        "../../outside.txt",
        "/tmp/outside.txt",
        r"C:\outside.txt",
        r"..\outside.txt",
        "",
    ],
)
def test_write_file_rejects_unsafe_paths(
    project_directory,
    filesystem_service,
    relative_path,
):
    with pytest.raises(ValueError):
        filesystem_service.write_file(
            project_directory,
            relative_path,
            "Unsafe content",
        )


def test_write_file_rejects_non_string_content(
    project_directory,
    filesystem_service,
):
    with pytest.raises(TypeError):
        filesystem_service.write_file(
            project_directory,
            "data.txt",
            123,
        )


def test_read_file(
    project_directory,
    filesystem_service,
):
    filesystem_service.write_file(
        project_directory,
        "README.md",
        "# Employee Management",
    )

    result = filesystem_service.read_file(
        project_directory,
        "README.md",
    )

    assert result == "# Employee Management"


def test_read_file_rejects_path_traversal(
    project_directory,
    filesystem_service,
):
    with pytest.raises(ValueError):
        filesystem_service.read_file(
            project_directory,
            "../outside.txt",
        )


def test_read_file_rejects_missing_file(
    project_directory,
    filesystem_service,
):
    with pytest.raises(FileNotFoundError):
        filesystem_service.read_file(
            project_directory,
            "missing.txt",
        )


def test_list_files(
    project_directory,
    filesystem_service,
):
    filesystem_service.write_file(
        project_directory,
        "README.md",
        "# Project",
    )

    filesystem_service.write_file(
        project_directory,
        "src/main/java/Employee.java",
        "public class Employee {}",
    )

    result = filesystem_service.list_files(project_directory)

    assert result == [
        "README.md",
        "src/main/java/Employee.java",
    ]


def test_list_files_returns_empty_list(
    project_directory,
    filesystem_service,
):
    result = filesystem_service.list_files(project_directory)

    assert result == []


def test_write_file_rejects_symlink_escape(
    tmp_path,
    filesystem_service,
):
    project_directory = tmp_path / "project"
    outside_directory = tmp_path / "outside"

    project_directory.mkdir()
    outside_directory.mkdir()

    link = project_directory / "external"
    
    try:
        link.symlink_to(outside_directory, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("Directory symlinks are unavailable in this environment.")

    with pytest.raises(ValueError):
        filesystem_service.write_file(
            project_directory,
            "external/unsafe.txt",
            "Must not be written outside.",
        )

    assert not (outside_directory / "unsafe.txt").exists()
