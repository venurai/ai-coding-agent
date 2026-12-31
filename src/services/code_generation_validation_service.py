
import re
from pathlib import PurePosixPath, PureWindowsPath


ALLOWED_EXTENSIONS = {
    ".java",
    ".xml",
    ".yml",
    ".yaml",
    ".properties",
    ".json",
    ".md",
    ".sql",
    ".html",
    ".css",
    ".js",
    ".txt",
}


def get_root_package(approved_packages: set[str]) -> str | None:
    """
    Derive the common root package from approved architecture packages.

    Example:
        com.example.employee.controller
        com.example.employee.service

    Returns:
        com.example.employee
    """
    if not approved_packages:
        return None

    package_parts = [
        package.split(".")
        for package in approved_packages
    ]

    common_parts = []

    for parts in zip(*package_parts):
        if all(part == parts[0] for part in parts):
            common_parts.append(parts[0])
        else:
            break

    # Avoid accepting an overly broad root such as "com".
    if len(common_parts) < 2:
        return None

    return ".".join(common_parts)



def is_package_approved(
    package_name: str,
    approved_packages: set[str],
    root_package: str | None,
) -> bool:
    """
    Check whether a Java package is allowed by the architecture.

    Allows:
    - Exact approved packages.
    - The common root package.
    - Subpackages of approved component packages.

    Does not automatically allow arbitrary subpackages of the root.
    """

    # Exact architecture package.
    if package_name in approved_packages:
        return True

    # Allow the common Spring Boot root package.
    if root_package and package_name == root_package:
        return True

    # Allow subpackages of approved component packages.
    # The root package is deliberately excluded.
    for approved_package in approved_packages:

        if approved_package == root_package:
            continue

        if package_name.startswith(approved_package + "."):
            return True

    return False



def validate_generated_code(
    generated_files: list[dict],
    architecture: dict,
    generation_status: str,
) -> list[str]:

    errors: list[str] = []

    if generation_status != "completed":
        errors.append(
            f"Generation status must be 'completed', "
            f"received '{generation_status}'."
        )

    if not generated_files:
        errors.append("No generated files were provided.")
        return errors

    seen_paths: set[str] = set()
    has_pom = False

    approved_packages = set(
        architecture.get("package_structure", [])
    )

    root_package = get_root_package(approved_packages)

    for index, generated_file in enumerate(generated_files):

        file_path = generated_file.get("file_path", "")
        file_name = generated_file.get("file_name", "")
        file_type = generated_file.get("file_type", "")
        content = generated_file.get("content", "")

        prefix = f"Generated file #{index + 1}"

        if not isinstance(file_path, str) or not file_path.strip():
            errors.append(f"{prefix}: File path is missing.")
            continue

        normalized_path = file_path.replace("\\", "/")
        posix_path = PurePosixPath(normalized_path)
        windows_path = PureWindowsPath(file_path)

        if posix_path.is_absolute() or windows_path.is_absolute():
            errors.append(
                f"{prefix}: Absolute file paths are not allowed: "
                f"'{file_path}'."
            )

        if windows_path.drive:
            errors.append(
                f"{prefix}: Windows drive paths are not allowed: "
                f"'{file_path}'."
            )

        if ".." in posix_path.parts:
            errors.append(
                f"{prefix}: Path traversal is not allowed: "
                f"'{file_path}'."
            )

        if normalized_path in seen_paths:
            errors.append(
                f"{prefix}: Duplicate file path '{normalized_path}'."
            )
        else:
            seen_paths.add(normalized_path)

        if file_name != posix_path.name:
            errors.append(
                f"{prefix}: File name does not match file path."
            )

        if not isinstance(content, str) or not content.strip():
            errors.append(
                f"{prefix}: File content cannot be empty."
            )

        suffix = posix_path.suffix.lower()

        if suffix not in ALLOWED_EXTENSIONS:
            errors.append(
                f"{prefix}: Unsupported file extension '{suffix}'."
            )

        if suffix == ".xml" and posix_path.name == "pom.xml":
            has_pom = True

        if suffix == ".java" and approved_packages:

            match = re.search(
                r"^\s*package\s+([\w.]+)\s*;",
                content,
                re.MULTILINE,
            )

            if not match:
                errors.append(
                    f"{prefix}: Java package declaration is missing."
                )

            elif not is_package_approved(
                package_name=match.group(1),
                approved_packages=approved_packages,
                root_package=root_package,
            ):
                errors.append(
                    f"{prefix}: Package '{match.group(1)}' "
                    f"is not in the approved architecture."
                )

        if file_type and suffix:

            expected_type = suffix.lstrip(".").lower()

            if file_type.lower() != expected_type:
                errors.append(
                    f"{prefix}: File type '{file_type}' does not "
                    f"match extension '{suffix}'."
                )

    if not has_pom:
        errors.append(
            "Required Maven project configuration pom.xml is missing."
        )

    return errors
