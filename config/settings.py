
from pathlib import Path

# ==================================
# PROJECT SETTINGS
# ==================================

# User's Downloads folder
# DOWNLOADS_FOLDER = Path.home() / "Downloads"
DOWNLOADS_FOLDER = Path.home() / "Downloads"

# Default folder to organize
SOURCE_FOLDER = DOWNLOADS_FOLDER
# Main folder for organized files
ORGANIZED_FOLDER = DOWNLOADS_FOLDER / "Organized"

# Log file location
LOG_FILE = Path(__file__).parent.parent / "logs" / "organizer.log"


# ==================================
# FILE CATEGORIES
# ==================================

FILE_CATEGORIES = {

    "Documents": [
        ".pdf", ".docx", ".doc", ".txt",
        ".xlsx", ".xls", ".pptx", ".ppt"
    ],

    "Images": [
        ".jpg", ".jpeg", ".png", ".gif",
        ".webp", ".svg", ".bmp", ".tiff"
    ],

    "Videos": [
        ".mp4", ".avi", ".mkv", ".mov",
        ".wmv", ".flv", ".webm"
    ],

    "Audio": [
        ".mp3", ".wav", ".aac", ".flac",
        ".ogg", ".m4a"
    ],

    "Archives": [
        ".zip", ".rar", ".7z", ".tar",
        ".gz"
    ],

    "Python": [
        ".py", ".ipynb"
    ],

    "Software": [
        ".exe", ".msi"
    ],

    "Web": [
        ".html", ".htm", ".css", ".js"
    ],

    "Data": [
        ".csv", ".json", ".xml", ".sql"
    ],

    "Others": []
}

# from pathlib import Path
#
# # ==================================
# # PROJECT SETTINGS
# # ==================================
#
# # Get the user's Downloads folder
# DOWNLOADS_FOLDER = Path.home() / "Downloads"
#
# # Main folder where organized files will be stored
# ORGANIZED_FOLDER = DOWNLOADS_FOLDER / "Organized"
#
# # ==================================
# # FILE CATEGORIES
# # ==================================
#
# FILE_CATEGORIES = {
#     "Documents": [
#         ".pdf",
#         ".docx",
#         ".doc",
#         ".txt",
#         ".xlsx",
#         ".pptx"
#     ],
#
#     "Images": [
#         ".jpg",
#         ".jpeg",
#         ".png",
#         ".gif",
#         ".webp"
#     ],
#
#     "Videos": [
#         ".mp4",
#         ".avi",
#         ".mkv",
#         ".mov"
#     ],
#
#     "Audio": [
#         ".mp3",
#         ".wav",
#         ".aac"
#     ],
#
#     "Archives": [
#         ".zip",
#         ".rar",
#         ".7z",
#         ".tar"
#     ],
#
#     "Python": [
#         ".py",
#         ".ipynb"
#     ]
# }
# LOG_FILE = Path(__file__).parent.parent / "logs" / "organizer.log"