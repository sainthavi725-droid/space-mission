"""Create the Space Mission project folder structure.

This script initializes all required directories under ``space_mission/``
so subsequent milestones have a consistent, predictable layout.
"""

from pathlib import Path


PROJECT_DIRS = [
    "business",
    "data/raw",
    "data/processed",
    "backend",
    "frontend",
    "documentation",
    "reporting",
]


def create_project_structure(base_dir: Path) -> list[Path]:
    """Create the ``space_mission`` root and its required subdirectories.

    Args:
        base_dir: Parent directory where ``space_mission/`` will be created.

    Returns:
        List of created directory paths.
    """
    project_root = base_dir / "space_mission"
    created_paths: list[Path] = []

    for relative_dir in PROJECT_DIRS:
        target_dir = project_root / relative_dir
        target_dir.mkdir(parents=True, exist_ok=True)
        created_paths.append(target_dir)

    return created_paths


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    dirs = create_project_structure(root)
    print(f"Created {len(dirs)} directories under {root / 'space_mission'}")
