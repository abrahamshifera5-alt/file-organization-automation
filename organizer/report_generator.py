
from datetime import datetime
from pathlib import Path


def generate_report(moved, failed, category_counts):

    # Create report folder
    report_folder = Path("reports")
    report_folder.mkdir(exist_ok=True)

    # Report file
    report_file = report_folder / "report.txt"

    # Current date and time
    current_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    # Create report content
    report = f"""
========================================
       FILE ORGANIZER REPORT
========================================

Date: {current_time}

Total files processed: {moved + failed}

Successfully moved: {moved}

Failed: {failed}


FILE CATEGORIES
----------------------------------------
"""

    for category, count in category_counts.items():
        report += f"{category}: {count} files\n"

    report += """
========================================
       END OF REPORT
========================================
"""

    # Save report
    with open(report_file, "w", encoding="utf-8") as file:
        file.write(report)

    return report_file
