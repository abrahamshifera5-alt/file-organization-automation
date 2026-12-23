
from pathlib import Path

from config.settings import DOWNLOADS_FOLDER
from organizer.file_scanner import scan_files
from organizer.file_categories import get_file_category
from organizer.file_mover import move_file
from organizer.report_generator import generate_report


def show_menu():
    print("\n" + "=" * 50)
    print("          PYTHON FILE ORGANIZER")
    print("=" * 50)
    print("1. Preview files")
    print("2. Organize files")
    print("3. Exit")
    print("=" * 50)


def preview_files(files):
    category_counts = {}

    for file in files:
        category = get_file_category(file)
        category_counts[category] = (
            category_counts.get(category, 0) + 1
        )

    print("\nFILE ORGANIZATION PREVIEW")
    print("-" * 50)

    for category, count in category_counts.items():
        print(f"{category}: {count} files")

    return category_counts


def organize_files(files, category_counts, selected_folder):

    organized_folder = selected_folder / "Organized"

    print(f"\nDestination: {organized_folder}")
    print("\nYou are about to move these files.")

    choice = input("Continue? (yes/no): ").strip().lower()

    if choice != "yes":
        print("Organization cancelled.")
        return

    moved = 0
    failed = 0

    for file in files:
        try:
            destination = move_file(file, organized_folder)

            print(
                f"Moved: {file.name} -> "
                f"{destination.parent.name}"
            )

            moved += 1

        except Exception as error:
            print(f"Failed: {file.name} - {error}")
            failed += 1

    report_file = generate_report(
        moved,
        failed,
        category_counts
    )

    print("\n" + "=" * 50)
    print("       ORGANIZATION COMPLETED")
    print("=" * 50)

    print(f"Successfully moved: {moved}")
    print(f"Failed: {failed}")
    print(f"Report saved: {report_file}")


def main():

    while True:

        show_menu()

        choice = input("Choose an option (1-3): ").strip()

        if choice in ["1", "2"]:

            folder_path = input(
                "Enter folder path (press Enter for Downloads): "
            ).strip()

            selected_folder = (
                Path(folder_path)
                if folder_path
                else DOWNLOADS_FOLDER
            )

            files = scan_files(selected_folder)

            print(f"\nTotal files found: {len(files)}")

            if not files:
                print("No files available.")
                continue

            category_counts = preview_files(files)

            if choice == "2":
                organize_files(
                    files,
                    category_counts,
                    selected_folder
                )

        elif choice == "3":
            print("\nThank you for using File Organizer!")
            break

        else:
            print("\nInvalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
