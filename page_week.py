"""Generate a dated, two-page weekly planning spread."""

from datetime import timedelta

from helper import Page, important_dates, make_canvas, week_key, week_range, week_title
from structure import WEEK_DIR


def draw_day(page, current_date, x, y, width, height):
    """
    Description: Draw a dated day section and its configured events.
    Parameter: Page, date, x/y coordinates, available width and height.
    Output: None; raises ValueError if events do not fit the section.
    """
    settings = page.settings
    weekday_name = settings.weekdays[current_date.weekday()]
    page.text(x, y + 14, f'{weekday_name} {current_date:%d.%m.}', 13, True)
    page.line(x, y + 23, x + min(width, 145), y + 23)

    event_y = y + 40
    for event_name, icon_filename in important_dates(current_date, 'week', settings):
        event_height = page.event_layout(event_name, icon_filename, width, 10)[2]
        if event_y + event_height - 12 > y + height - 10:
            raise ValueError(f'Too many weekly events for {current_date}.')

        event_y += page.event(x, event_y, event_name, icon_filename, width, 10)


def generate_weekly_overview(canvas, monday, settings):
    """
    Description: Draw Monday-Wednesday and Thursday-Sunday on two pages.
    Parameter: Canvas, week-start Monday and journal settings.
    Output: None; adds two dated weekly pages.
    """
    sunday = monday + timedelta(days=6)
    month_name = settings.months[monday.month - 1]
    if sunday.month != monday.month:
        month_name += ' / ' + settings.months[sunday.month - 1]

    title = f'{month_name} | {week_title(monday, settings)}'

    for page_index in range(2):
        page = Page(canvas, settings)
        page.header(title, week_range(monday))
        day_top = 140
        day_height = (page.height - page.margin - day_top) / 3
        day_width = page.width - 2 * page.margin

        if page_index == 0:
            weekday_offsets = range(3)
        else:
            weekday_offsets = range(3, 5)

        for row_index, weekday_offset in enumerate(weekday_offsets):
            current_date = monday + timedelta(days=weekday_offset)
            draw_day(page, current_date, page.margin,
                     day_top + row_index * day_height, day_width, day_height)

        if page_index == 1:
            weekend_gap = 24
            weekend_width = (day_width - weekend_gap) / 2
            weekend_y = day_top + 2 * day_height

            for column_index in range(2):
                current_date = monday + timedelta(days=5 + column_index)
                weekend_x = page.margin + column_index * (weekend_width + weekend_gap)
                draw_day(page, current_date, weekend_x, weekend_y,
                         weekend_width, day_height)

        page.finish()


def create_weekly_inlay(weeks, settings, folder=WEEK_DIR):
    """
    Description: Generate one two-page PDF for each requested week.
    Parameter: Iterable of Monday dates, settings and output folder.
    Output: Dictionary mapping week-start dates to PDF paths.
    """
    weekly_pdf_paths = {}

    for monday in weeks:
        pdf_path = folder / f'inlay_week_{week_key(monday)}.pdf'
        canvas = make_canvas(pdf_path, settings, week_title(monday, settings))
        generate_weekly_overview(canvas, monday, settings)
        canvas.save()
        weekly_pdf_paths[monday] = pdf_path

    return weekly_pdf_paths
