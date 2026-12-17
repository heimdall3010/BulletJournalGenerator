"""Create a portrait, three-column annual calendar."""

import calendar

from helper import Page, make_canvas
from structure import YEAR_CALENDAR_PDF


def create_year_calendar_page(year, settings, path=YEAR_CALENDAR_PDF):
    """
    Description: Draw twelve mini-calendars in three columns and four rows.
    Parameter: year, journal settings and PDF output path.
    Output: Path of the one-page annual calendar PDF.
    """
    canvas = make_canvas(path, settings, f'Year Calendar {year}')
    page = Page(canvas, settings)
    page.header(str(year))

    number_of_columns = 3
    number_of_rows = 4
    column_gap = 18
    row_gap = 15
    calendar_top = 130
    calendar_bottom = page.height - page.margin

    month_width = (
        page.width - 2 * page.margin - (number_of_columns - 1) * column_gap
    ) / number_of_columns
    month_height = (
        calendar_bottom - calendar_top - (number_of_rows - 1) * row_gap
    ) / number_of_rows

    day_width = month_width / 7
    day_height = (month_height - 40) / 6
    year_calendar = calendar.Calendar(firstweekday=calendar.MONDAY)

    for month in range(1, 13):
        row_index, column_index = divmod(month - 1, number_of_columns)
        month_x = page.margin + column_index * (month_width + column_gap)
        month_y = calendar_top + row_index * (month_height + row_gap)

        page.text(
            month_x + month_width / 2,
            month_y + 12,
            settings.months[month - 1],
            12,
            True,
            align='center',
        )
        page.line(month_x, month_y + 20, month_x + month_width, month_y + 20)

        for weekday_index, weekday_name in enumerate(settings.weekdays):
            day_x = month_x + (weekday_index + .5) * day_width
            page.text(day_x, month_y + 33, weekday_name, 8, align='center')

        month_weeks = year_calendar.monthdayscalendar(year, month)
        for week_index, week_days in enumerate(month_weeks):
            for weekday_index, day_number in enumerate(week_days):
                if day_number == 0:
                    continue

                day_x = month_x + (weekday_index + .5) * day_width
                day_y = month_y + 48 + week_index * day_height
                page.text(
                    day_x,
                    day_y,
                    day_number,
                    10,
                    align='center',
                    grey=.45 if weekday_index >= 5 else 0,
                )

    page.finish()
    canvas.save()
    return path
