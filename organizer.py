import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt"},
    "Spreadsheets": {".csv", ".xls", ".xlsx", ".ods"},
    "Videos": {".mp4", ".mov", ".mkv", ".avi"},
    "Audio": {".mp3", ".wav", ".aac", ".flac"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".java", ".c", ".cpp", ".js", ".html", ".css"},
}


def category_for(file_path: Path) -> str:
    """Return the folder category for a file."""
    extension = file_path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def available_destination(destination: Path) -> Path:
    """Choose a destination that does not overwrite an existing file."""
    if not destination.exists():
        return destination
    number = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem}_{number}{destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        number += 1


def plan_moves(folder: Path) -> list[tuple[Path, Path]]:
    """Create a safe move plan for files directly inside a folder."""
    moves = []
    for source in sorted(folder.iterdir()):
        if not source.is_file():
            continue
        destination_folder = folder / category_for(source)
        destination = available_destination(destination_folder / source.name)
        moves.append((source, destination))
    return moves


def organize(folder: Path, dry_run: bool = True) -> tuple[int, int]:
    """Preview or perform file moves and return success and failure counts."""
    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder}")
    if not folder.is_dir():
        raise NotADirectoryError(f"Not a folder: {folder}")

    successful = 0
    failed = 0

    for source, destination in plan_moves(folder):
        if dry_run:
            print(f"[DRY RUN] {source.name} -> {destination.parent.name}/{destination.name}")
            successful += 1
            continue

        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            final_destination = available_destination(destination)
            shutil.move(str(source), str(final_destination))
            print(
                f"[MOVED] {source.name} -> "
                f"{final_destination.parent.name}/{final_destination.name}"
            )
            successful += 1
        except OSError as error:
            print(f"[ERROR] {source.name}: {error}")
            failed += 1

    return successful, failed


def main() -> int:
    """Read command-line options and start the organizer."""
    parser = argparse.ArgumentParser(
        description="Organize files into folders by file type."
    )
    parser.add_argument("folder", type=Path, help="Folder to organize")
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Move files; without this option, show a preview only",
    )
    arguments = parser.parse_args()

    try:
        successful, failed = organize(
            arguments.folder.expanduser().resolve(),
            dry_run=not arguments.apply,
        )
    except (FileNotFoundError, NotADirectoryError, PermissionError) as error:
        parser.error(str(error))

    mode = "previewed" if not arguments.apply else "organized"
    print(f"Finished: {successful} file(s) {mode}; {failed} failed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
