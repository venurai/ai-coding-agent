
import os
from pathlib import Path, PurePosixPath, PureWindowsPath


class FilesystemService:
    """Provides safe filesystem operations within a project directory."""

    def create_project_directory(self, project_path: str | Path) -> Path:
        """
        Atomically create a new project directory.

        Raises:
            FileExistsError: If the destination already exists.
            OSError: If directory creation fails.
        """
        path = Path(project_path).expanduser()

        # exist_ok=False is intentional: never reuse an existing folder.
        path.mkdir(parents=False, exist_ok=False)

        return path.resolve(strict=True)

    def _resolve_project_root(self, project_directory: str | Path) -> Path:
        root = Path(project_directory).expanduser().resolve(strict=True)

        if not root.is_dir():
            raise NotADirectoryError(
                f"Project path is not a directory: {root}"
            )

        return root

    def _resolve_safe_path(
        self,
        project_directory: str | Path,
        relative_path: str | Path,
        *,
        must_exist: bool = False,
    ) -> Path:
        """Resolve a relative path and ensure it remains inside the project."""
        root = self._resolve_project_root(project_directory)
        raw_path = str(relative_path)

        if not raw_path.strip():
            raise ValueError("File path cannot be empty.")

        # Check both POSIX and Windows path syntax, regardless of host OS.
        posix_path = PurePosixPath(raw_path)
        windows_path = PureWindowsPath(raw_path)

        if (
            posix_path.is_absolute()
            or windows_path.is_absolute()
            or windows_path.drive
            or ".." in posix_path.parts
            or ".." in windows_path.parts
        ):
            raise ValueError("File path must be relative and stay inside the project directory.")

        target = root.joinpath(*posix_path.parts)

        if must_exist:
            resolved = target.resolve(strict=True)
        else:
            # Resolve existing parent components to detect symlink escapes.
            resolved_parent = target.parent.resolve(strict=True)
            resolved = resolved_parent / target.name

        if not resolved.is_relative_to(root):
            raise ValueError("File path escapes the project directory.")

        return resolved

    def write_file(
        self,
        project_directory: str | Path,
        relative_path: str | Path,
        content: str,
    ) -> Path:
        """
        Create a new file without overwriting an existing file.

        Parent directories are created when needed.
        """
        if not isinstance(content, str):
            raise TypeError("File content must be a string.")

        root = self._resolve_project_root(project_directory)
        raw_path = str(relative_path)

        if not raw_path.strip():
            raise ValueError("File path cannot be empty.")

        posix_path = PurePosixPath(raw_path)
        windows_path = PureWindowsPath(raw_path)

        if (
            posix_path.is_absolute()
            or windows_path.is_absolute()
            or windows_path.drive
            or ".." in posix_path.parts
            or ".." in windows_path.parts
        ):
            raise ValueError("File path must be relative and stay inside the project directory.")

        target = root.joinpath(*posix_path.parts)
        target.parent.mkdir(parents=True, exist_ok=True)

        # Resolve after creating parent directories. This catches symlink
        # parents that point outside the approved project directory.
        resolved = target.parent.resolve(strict=True) / target.name

        if not resolved.is_relative_to(root):
            raise ValueError("File path escapes the project directory.")

        # mode='x' uses exclusive creation and refuses to overwrite.
        with resolved.open("x", encoding="utf-8", newline="") as file:
            file.write(content)

        return resolved

    def read_file(
        self,
        project_directory: str | Path,
        relative_path: str | Path,
    ) -> str:
        """Read a file only when its resolved path is inside the project."""
        target = self._resolve_safe_path(
            project_directory,
            relative_path,
            must_exist=True,
        )

        if not target.is_file():
            raise IsADirectoryError(f"Path is not a file: {target}")

        return target.read_text(encoding="utf-8")

    def list_files(self, project_directory: str | Path) -> list[str]:
        """Return relative paths of regular files inside the project."""
        root = self._resolve_project_root(project_directory)
        results: list[str] = []

        for current_root, directories, filenames in os.walk(
            root,
            followlinks=False,
        ):
            current = Path(current_root)

            # Do not traverse symlinked directories.
            directories[:] = [
                name
                for name in directories
                if not (current / name).is_symlink()
            ]

            for filename in filenames:
                file_path = current / filename

                if file_path.is_symlink():
                    continue

                if file_path.is_file():
                    results.append(
                        file_path.relative_to(root).as_posix()
                    )

        return sorted(results)
