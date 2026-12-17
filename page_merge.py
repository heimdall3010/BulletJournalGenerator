"""Assemble the cover, annual calendar and ordered journal spreads."""

from pathlib import Path

from helper import week_month
from imports import PdfReader, PdfWriter


def add_pdf(writer, pdf_path):
    """
    Description: Append all pages of a PDF in their original order.
    Parameter: Destination PdfWriter and path of the source PDF.
    Output: None.
    """
    reader = PdfReader(str(pdf_path))
    for pdf_page in reader.pages:
        writer.add_page(pdf_page)


def merge_pdf(
    year, monthly_pdf_paths, weekly_pdf_paths, practice_pdf_paths,
    output, front=None, year_calendar=None,
):
    """
    Description: Assemble all journal pages and add monthly bookmarks.
    Parameter: Year; monthly, weekly and practice path maps; output path;
               optional cover and annual-calendar paths.
    Output: Number of pages in the merged PDF.
    """
    if set(weekly_pdf_paths) != set(practice_pdf_paths):
        raise ValueError('Each weekly spread must have a matching practice spread.')

    writer = PdfWriter()
    if front is not None:
        add_pdf(writer, front)

    if year_calendar is not None:
        year_calendar_start = len(writer.pages)
        add_pdf(writer, year_calendar)
        writer.add_outline_item(str(year), year_calendar_start)

    for month, monthly_pdf_path in sorted(monthly_pdf_paths.items()):
        month_start = len(writer.pages)
        add_pdf(writer, monthly_pdf_path)
        writer.add_outline_item(f'{year}-{month:02d}', month_start)

        for monday in sorted(weekly_pdf_paths):
            if week_month(monday, year) == month:
                add_pdf(writer, weekly_pdf_paths[monday])
                add_pdf(writer, practice_pdf_paths[monday])

    writer.add_metadata({
        '/Title': f"Musician's Bullet Journal {year}",
        '/Author': 'Deniz Inan',
    })
    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open('wb') as output_file:
        writer.write(output_file)

    return len(writer.pages)
