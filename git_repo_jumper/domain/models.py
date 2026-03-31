from __future__ import annotations
from dataclasses import dataclass, fields
from pathlib import Path


@dataclass(slots=True)
class Repo:
    """
    Repository information from config.

    Attributes
    ----------
    name : str
        Repository name (can be derived from path if missing).
    path : str
        Repository path.
    show : bool
        Whether to show this repository in the list (default True).
    fav : bool
        Whether this repository is a favorite (default False).
    git_info : GitStatus | None
        Git status information for this repository or None if not yet fetched.
    example_git_info : GitStatus | None
        Example git status information used in example mode.
    """
    name: str
    path: str
    show: bool = True
    fav: bool = False
    git_info: GitInfo | None = None
    example_git_info: GitInfo | None = None


@dataclass(slots=True, frozen=True)
class Config:
    """
    Configuration data for git-repo-jumper.
    """
    config_path: Path
    repo_selector_column_widths: RepoSelectorColumnWidths
    git_tool_name: str | None
    github_username: str | None
    repos: list[Repo] | None
    example_mode: bool = False


@dataclass(slots=True, frozen=True)
class ColumnWidthConfig:
    """
    Column width configuration with a minimum width and an optional maximum.

    Attributes
    ----------
    min : int
        The minimum width of the column.
    max : int | None
        The absolute maximum width. The column will never exceed this value.
    """
    min: int
    max: int | None = None


@dataclass(slots=True)
class RepoSelectorColumnWidths:
    """
    Maximum column widths for the repository selector UI (e.g. fuzzy finder).
    """
    name: int | ColumnWidthConfig = 20
    current_branch_name: int | ColumnWidthConfig = 15
    status: int | ColumnWidthConfig = 10
    github_repo_name: int | ColumnWidthConfig = 20


    def total(self) -> int:
        """Returns the total width of all columns combined."""
        def min_width(v: int | ColumnWidthConfig) -> int:
            return v.min if isinstance(v, ColumnWidthConfig) else v
        return sum(min_width(getattr(self, f.name)) for f in fields(self))


@dataclass(slots=True, frozen=True)
class GitInfo:
    """
    Git status information for a repository.

    Attributes
    ----------
    valid : bool
        Whether the repository path is valid.
    error : str | None
        Error message if invalid, else None.
    current_branch_name : str
        Current branch name.
    status : str
        Status summary (clean, changes, ahead/behind).
    changes : int
        Number of uncommitted changes.
    github_repo_name : str
        GitHub repository name.
    """
    valid: bool = False
    error: str | None = None
    current_branch_name: str | None = None
    status: str | None = None
    changes: int | None = None
    github_repo_name: str | None = None

    @property
    def github_repo_display(self) -> str:
        return self.github_repo_name or '-'

    @staticmethod
    def invalid(error: str) -> GitInfo:
        """
        Factory method to create an invalid `GitInfo` instance with an error
        message.
        """
        return GitInfo(valid=False, error=error)

