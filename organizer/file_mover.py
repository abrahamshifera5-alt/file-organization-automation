
import shutil
import logging
from pathlib import Path

from organizer.file_categories import get_file_category


logger = logging.getLogger(__name__)


def move_file(file_path, organized_folder):

    try:
        file_path = Path(file_path)
        organized_folder = Path(organized_folder)

        # Identify file category
        category = get_file_category(file_path)

        # Create category folder
        destination_folder = organized_folder / category
        destination_folder.mkdir(parents=True, exist_ok=True)

        # Destination file
        destination = destination_folder / file_path.name

        # Prevent overwriting existing files
        counter = 1

        while destination.exists():

            new_name = (
                f"{file_path.stem}_{counter}{file_path.suffix}"
            )

            destination = destination_folder / new_name
            counter += 1

        # Move file
        shutil.move(str(file_path), str(destination))

        logger.info("Moved %s to %s", file_path, destination)

        return destination

    except Exception as error:

        logger.error("Failed to move %s: %s", file_path, error)

        raise
