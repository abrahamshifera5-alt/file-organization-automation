
from config.settings import FILE_CATEGORIES


def get_file_category(file_path):
    """
    Identify the category of a file
    based on its extension.
    """

    extension = file_path.suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():

        if extension in extensions:
            return category

    return "Others"
