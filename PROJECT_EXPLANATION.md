# Project Explanation — CrunchyCode Task 1

## 1. What is this project?
The Downloads Folder Organizer is a Python program that automatically sorts files into separate folders based on their file extensions. For example, image files go into an Images folder and PDF or Word files go into a Documents folder.

## 2. What each file contains

### src/organizer.py
This is the main program. It contains:
- `CATEGORIES`: extension groups used to recognize common file types.
- `category_for()`: decides which category a file belongs to.
- `available_destination()`: finds a new filename if the destination already exists, helping avoid overwriting.
- `plan_moves()`: prepares a list of files and their proposed destinations.
- `organize()`: previews the changes or performs the moves.
- `main()`: reads the command-line arguments and starts the program.

### tests/test_organizer.py
This file checks that important features work. It tests file categories, duplicate-name handling, move planning, preview mode, actual moving, empty folders, and missing folders.

### requirements.txt
This file lists third-party Python packages. It is empty because this project uses built-in Python modules only.

### README.md
This file gives the project overview, file list, requirements, and commands for running the program and tests.

### .gitignore
This file tells Git not to track temporary Python files, virtual environments, and operating-system metadata.

### __init__.py files
These empty files identify the `src` and `tests` folders as Python packages.

## 3. How the program works
1. You provide the path of a folder.
2. The program checks the file extension of each file directly inside that folder.
3. It selects a category such as Images, Documents, Audio, or Others.
4. By default, it displays a preview and does not move anything.
5. If you add `--apply`, it creates category folders and moves the files.
6. If a filename already exists, it chooses a numbered filename instead of overwriting it.

## 4. How to run
Preview:
`python src/organizer.py "path/to/test-folder"`

Move files:
`python src/organizer.py "path/to/test-folder" --apply`

Run automated tests:
`python -m unittest discover -s tests -v`

## 5. Important safety note
Test the program on a temporary sample folder first. Preview the planned changes before using `--apply` on important files. The program processes only files directly inside the selected folder; it does not recursively organize nested folders.

## 6. Assignment evidence
Capture your own screenshots showing the sample folder before and after organization. Complete any required Git commits on the actual dates you make them.
