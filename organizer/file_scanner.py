
from pathlib import Path

from config.settings import SOURCE_FOLDER, ORGANIZED_FOLDER


def scan_files(source_folder=None):

    if source_folder is None:
        source_folder = SOURCE_FOLDER

    source_folder = Path(source_folder)

    files = []

    if not source_folder.exists():
        print(f"Folder not found: {source_folder}")
        return files

    if not source_folder.is_dir():
        print(f"Not a folder: {source_folder}")
        return files

    # Prevent scanning the output folder itself
    if source_folder.resolve() == ORGANIZED_FOLDER.resolve():
        print("Cannot scan the Organized folder.")
        return files

    for item in source_folder.iterdir():

        if item.is_file():
            files.append(item)

    return files
