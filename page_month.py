"""Generate monthly calendar and planning spreads."""

import calendar
from datetime import date

from helper import Page, important_dates, make_canvas
from quotes import monthly_quote
from structure import MONTH_DIR


def calculate_row_heights(minimum_heights, available_height):
    """
    Description: Distribute available height across calendar rows.
    Parameter: Minimum required heights and total available design points.
    Output: Row heights; equal spacing is retained whenever content fits.
    """
    if sum(minimum_heights) > available_height:
        raise ValueError('Too many monthly events to fit on one page.')

    row_heights = list(minimum_heights)
    remaining_rows = set(range(len(minimum_heights)))
    remaining_height = available_height

    while remaining_rows:
        equal_height = remaining_height / len(remaining_rows)
        oversized_rows = {
            row_index for row_index in remaining_rows
            if minimum_heights[row_index] > equal_height
        }
        if not oversized_rows:
            for row_index in remaining_rows:
                row_heights[row_index] = equal_height
            break

        remaining_height -= sum(
            minimum_heights[row_index] for row_index in oversized_rows
        )
        remaining_rows -= oversized_rows

    return row_heights


def generate_month_overview(canvas, year, month, settings):
    """
    Description: Draw the month heading, quotation and two-column calendar.
    Parameter: PDF canvas, year, month (1-12) and journal settings.
    Output: None; adds one monthly overview page.
    """
    page = Page(canvas, settings)
    month_name = settings.months[month - 1]
    page.header(f'{month_name} | {year}')

    quotation, author = monthly_quote(month, settings.lang)
    content_width = page.width - 2 * page.margin
    quotation_top = 106
    quotation_lines = page.wrapped(f'"{quotation}"', content_width, 11)
    for line_index, quotation_line in enumerate(quotation_lines):
        page.text(page.margin, quotation_top + line_index * 14, quotation_line, 11)

    author_top = quotation_top + len(quotation_lines) * 14 + 2
    author_lines = page.wrapped(author, content_width, 9)
    for line_index, author_line in enumerate(author_lines):
        page.text(page.margin, author_top + line_index * 12,
                  author_line, 9, grey=.35)

    number_of_days = calendar.monthrange(year, month)[1]
    number_of_rows = 16
    column_gap = 24
    column_width = (content_width - column_gap) / 2
    calendar_top = max(145, author_top + len(author_lines) * 12 + 8)
    calendar_bottom = page.height - page.margin

    event_font_size = 8
    event_indent = 76
    minimum_row_heights = [19] * number_of_rows
    events_by_day = {}

    # Measure all entries first, including days with coincident birthdays.
    for day_number in range(1, number_of_days + 1):
        current_date = date(year, month, day_number)
        day_events = important_dates(current_date, 'month', settings)
        events_by_day[day_number] = day_events
        if not day_events:
            continue

        multi_event_day = len(day_events) > 1
        event_width = column_width - event_indent if multi_event_day else column_width
        event_offset = 11 if multi_event_day else 23
        event_height = sum(
            page.event_layout(name, icon, event_width, event_font_size)[2]
            for name, icon in day_events
        )
        row_index = (day_number - 1) % number_of_rows

        # The final baseline is 12 points before the accumulated event height.
        required_height = event_offset + event_height - 12 + 8
        minimum_row_heights[row_index] = max(
            minimum_row_heights[row_index], required_height
        )

    row_heights = calculate_row_heights(
        minimum_row_heights, calendar_bottom - calendar_top
    )

    row_positions = [calendar_top]
    for row_height in row_heights[:-1]:
        row_positions.append(row_positions[-1] + row_height)

    for day_number in range(1, number_of_days + 1):
        column_index, row_index = divmod(day_number - 1, number_of_rows)
        day_x = page.margin + column_index * (column_width + column_gap)
        day_y = row_positions[row_index]
        row_height = row_heights[row_index]

        current_date = date(year, month, day_number)
        weekday_name = settings.weekdays[current_date.weekday()]
        page.text(day_x, day_y + 11, f'{weekday_name} {day_number:02d}.{month:02d}', 11)

        day_events = events_by_day[day_number]
        if len(day_events) > 1:
            # Put coincident events beside the date to retain a compact row.
            event_x = day_x + event_indent
            event_y = day_y + 11
            event_width = column_width - event_indent
        else:
            event_x = day_x
            event_y = day_y + 23
            event_width = column_width

        for event_name, icon_filename in day_events:
            event_y += page.event(
                event_x, event_y, event_name, icon_filename,
                event_width, event_font_size
            )

        divider_y = day_y + row_height - 3
        page.line(day_x, divider_y, day_x + column_width, divider_y, .8, .4)

    page.finish()


def generate_note_page(canvas, year, month, settings):
    """
    Description: Draw the month's goals, events and tasks.
    Parameter: PDF canvas, year, month and journal settings.
    Output: None; adds one monthly planning page.
    """
    page = Page(canvas, settings)
    page.header(
        f'{settings.months[month - 1]} | {year}',
        settings.translate('Monthly plan', 'Monatsplanung'),
    )
    sections = [
        (settings.translate('Main goals', 'Hauptziele'), 138, 325),
        (settings.translate('Events', 'Termine'), 345, 525),
        (settings.translate('Tasks', 'Aufgaben'), 545, page.height - page.margin),
    ]

    for section_title, section_top, section_bottom in sections:
        page.text(page.margin, section_top, section_title, 13, True)
        page.line(page.margin, section_top + 9,
                  page.width - page.margin, section_top + 9)

        for bullet_y in range(section_top + 32, int(section_bottom), 25):
            page.canvas.setFillGray(.35)
            page.canvas.circle(
                page.margin + 3, page.height - bullet_y + 3,
                1.15, stroke=0, fill=1
            )

    page.finish()


def create_monthly_inlay(year, settings, months=range(1, 13), folder=MONTH_DIR):
    """
    Description: Generate a two-page PDF for each requested month.
    Parameter: year, settings, iterable of months and output folder.
    Output: Dictionary mapping month numbers to PDF paths.
    """
    monthly_pdf_paths = {}

    for month in months:
        pdf_path = folder / f'inlay_month_{month}.pdf'
        canvas = make_canvas(pdf_path, settings, f'{settings.months[month - 1]} {year}')
        generate_month_overview(canvas, year, month, settings)
        generate_note_page(canvas, year, month, settings)
        canvas.save()
        monthly_pdf_paths[month] = pdf_path

    return monthly_pdf_paths
