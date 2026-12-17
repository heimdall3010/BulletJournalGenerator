"""Command-line entry point for the Musician's Bullet Journal Generator."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

from constants import DEFAULT_YEAR, LANG, PAGE_SIZE, PORTRAIT_PRINT, SHOW_IMPORTANT_DATES
from helper import Settings, week_month, weeks_in_year
from page_front import create_front_page
from page_merge import merge_pdf
from page_month import create_monthly_inlay
from page_practice import create_practice_inlay
from page_week import create_weekly_inlay
from page_year_calender import create_year_calendar_page
from structure import (
    FRONT_PDF, MONTH_DIR, OUTPUT_PDF, PRACTICE_DIR, ROOT_DIR,
    WEEK_DIR, YEAR_CALENDAR_PDF,
)


def create_bullet_journal(
    year=DEFAULT_YEAR,
    settings=None,
    output=OUTPUT_PDF,
    sample_month=None,
    keep_inlays=False,
):
    """
    Description: Generate a complete journal or a six-page monthly sample.
    Parameter: Year, settings, output PDF path, optional sample month
               and flag to retain intermediate PDFs.
    Output: Path of the merged journal PDF.
    """
    settings = settings if settings is not None else Settings()

    if not 2 <= year <= 9998:
        raise ValueError('Year must be between 2 and 9998.')
    if sample_month is not None and not 1 <= sample_month <= 12:
        raise ValueError('Sample month must be between 1 and 12.')

    selected_weeks = list(weeks_in_year(year))
    selected_months = list(range(1, 13))

    if sample_month is not None:
        selected_months = [sample_month]
        month_weeks = [
            monday for monday in selected_weeks
            if week_month(monday, year) == sample_month
        ]

        # Prefer a complete week beginning in the requested calendar month.
        selected_monday = next(
            (
                monday for monday in month_weeks
                if monday.month == sample_month and monday.year == year
            ),
            month_weeks[0],
        )
        selected_weeks = [selected_monday]

    def build_journal(project_folder):
        """
        Description: Generate inlays and merge them in calendar order.
        Parameter: Root folder used to store intermediate PDF files.
        Output: Page count of the merged journal.
        """
        front_path = None
        year_calendar_path = None

        if sample_month is None:
            front_path = project_folder / FRONT_PDF.relative_to(ROOT_DIR)
            year_calendar_path = project_folder / YEAR_CALENDAR_PDF.relative_to(ROOT_DIR)
            create_front_page(year, settings, front_path)
            create_year_calendar_page(year, settings, year_calendar_path)

        monthly_pdf_paths = create_monthly_inlay(
            year, settings, selected_months,
            project_folder / MONTH_DIR.relative_to(ROOT_DIR),
        )
        weekly_pdf_paths = create_weekly_inlay(
            selected_weeks, settings, project_folder / WEEK_DIR.relative_to(ROOT_DIR)
        )
        practice_pdf_paths = create_practice_inlay(
            selected_weeks, settings, project_folder / PRACTICE_DIR.relative_to(ROOT_DIR)
        )

        return merge_pdf(
            year, monthly_pdf_paths, weekly_pdf_paths, practice_pdf_paths,
            output, front_path, year_calendar_path
        )

    if keep_inlays:
        page_count = build_journal(ROOT_DIR)
    else:
        with TemporaryDirectory(prefix='musicians_journal_') as temporary_folder:
            page_count = build_journal(Path(temporary_folder))

    output_path = Path(output)
    print(f'Created {output_path.resolve()} ({page_count} pages)')
    return output_path


def main():
    """
    Description: Parse command-line options and start journal generation.
    Parameter: None; reads the command-line arguments.
    Output: None.
    """
    parser = argparse.ArgumentParser(
        description="Generate a musician's bullet journal."
    )
    parser.add_argument('year', nargs='?', type=int, default=DEFAULT_YEAR)
    parser.add_argument('--lang', choices=['en', 'de'], default=LANG)
    parser.add_argument('--page-size', type=str.upper, choices=['A4', 'A5'],
                        default=PAGE_SIZE)
    parser.add_argument('--sample', type=int, choices=range(1, 13), metavar='MONTH',
                        help='Generate one six-page sample without cover.')
    parser.add_argument('--output', type=Path, default=None)
    parser.add_argument(
        '--important-dates', action=argparse.BooleanOptionalAction,
        default=SHOW_IMPORTANT_DATES, help='Show configured calendar events.',
    )
    parser.add_argument(
        '--portrait-print', action=argparse.BooleanOptionalAction,
        default=PORTRAIT_PRINT,
        help='Rotate landscape content clockwise onto portrait sheets.',
    )
    parser.add_argument('--keep-inlays', action='store_true',
                        help='Keep individual PDFs in project folders.')

    arguments = parser.parse_args()
    output_path = arguments.output or (
        ROOT_DIR / 'journal_sample.pdf' if arguments.sample else OUTPUT_PDF
    )
    settings = Settings(
        lang=arguments.lang,
        page_size=arguments.page_size,
        show_dates=arguments.important_dates,
        portrait_print=arguments.portrait_print,
    )
    create_bullet_journal(
        arguments.year, settings, output_path, arguments.sample, arguments.keep_inlays
    )


if __name__ == '__main__':
    main()
