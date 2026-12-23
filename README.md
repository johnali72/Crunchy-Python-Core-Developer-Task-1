# CrunchyCode Task 1 — Downloads Folder Organizer

## Project overview
This is a Python command-line program that sorts files into folders according to their file extensions.

## Files and folders
- `src/organizer.py`: Main application code. It identifies file types, prepares a move plan, previews changes, and moves files when requested.
- `src/__init__.py`: Marks `src` as a Python package so tests can import the application.
- `tests/test_organizer.py`: Automated tests for categorization, preview mode, file movement, duplicate names, and invalid folders.
- `tests/__init__.py`: Marks `tests` as a Python package.
- `requirements.txt`: External dependencies list. It is empty because the project uses only Python's standard library.
- `.gitignore`: Lists generated files and folders that Git should ignore.
- `PROJECT_EXPLANATION.md`: Plain-language explanation of the project and how to run it.

## Requirements
Python 3.12 or later. No third-party packages are required.

## Run
Preview first:
```bash
python src/organizer.py "path/to/test-folder"
```

Apply after reviewing the preview:
```bash
python src/organizer.py "path/to/test-folder" --apply
```

Run tests:
```bash
python -m unittest discover -s tests -v
```

Capture your own before-and-after screenshots for the assignment evidence. Do not claim Git commits or screenshots that you have not created.
