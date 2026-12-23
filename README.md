
# Python File Organizer

A Python automation project that automatically organizes files
into categories based on their file extensions.

## Features

- Automatically scans folders for files.
- Organizes files into categories.
- Supports custom folder selection.
- Categorizes documents, images, videos, audio, archives,
  Python files, software, web files, and data files.
- Prevents overwriting files with duplicate names.
- Records file operations using logging.
- Generates organization reports.
- Provides an interactive command-line menu.

## Project Structure

```text
day_97_file_organization_automation/
│
├── main.py
│
├── organizer/
│   ├── __init__.py
│   ├── file_scanner.py
│   ├── file_mover.py
│   ├── file_categories.py
│   └── report_generator.py
│
├── config/
│   ├── __init__.py
│   └── settings.py
│
├── logs/
│   └── organizer.log
│
├── reports/
│   └── report.txt
│
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project:

```bash
cd day_97_file_organization_automation
```

3. Run the application:

```bash
python main.py
```

## Usage

Choose an option from the menu:

1. Preview files.
2. Organize files.
3. Exit.

Enter the folder path you want to organize.
Press Enter to use the default Downloads folder.

## Technologies

- Python 3
- pathlib
- shutil
- logging
- datetime

## Author

Python 100 Days of Code - Day 97

## License

MIT License
