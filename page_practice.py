"""Create weekly repertoire and practice-tracker pages."""

from helper import Page, make_canvas, week_key, week_range, week_title
from structure import PRACTICE_DIR


def generate_practice_tracker(canvas, monday, settings):
    """
    Description: Draw the six-row practice grid with twelve hourly cells.
    Parameter: Canvas, week-start Monday and journal settings.
    Output: None; adds one landscape-design practice tracker.
    """
    page = Page(canvas, settings, is_landscape=True)
    page.header(
        settings.translate('Practice Tracker', 'Übungstracker'),
        f'{week_title(monday, settings)} | {week_range(monday)}',
    )

    grid_left = page.margin + 42
    grid_right = page.width - page.margin
    grid_top = 169
    grid_bottom = page.height - page.margin - 25
    maximum_hours = 12
    number_of_pieces = 6

    cell_width = (grid_right - grid_left) / maximum_hours
    cell_height = (grid_bottom - grid_top) / number_of_pieces

    page.text(page.margin, 147, settings.translate('No.', 'Nr.'), 10, grey=.35)

    for hour in range(maximum_hours + 1):
        hour_x = grid_left + hour * cell_width
        page.text(hour_x, 151, f'{hour} h', 10, align='center')
        page.line(hour_x, grid_top, hour_x, grid_bottom, .35, .65)

    for row_index in range(number_of_pieces + 1):
        row_y = grid_top + row_index * cell_height
        page.line(grid_left, row_y, grid_right, row_y, .35, .55)
        if row_index < number_of_pieces:
            page.text(page.margin + 13, row_y + cell_height / 2 + 4,
                      row_index + 1, 15, True, 'center')

    page.text(
        page.margin,
        grid_bottom + 23,
        settings.translate(
            '1 cell = 1 hour of cumulative weekly practice.',
            '1 Feld = 1 Stunde kumulierte Übezeit pro Woche.',
        ),
        10,
        grey=.35,
    )
    page.finish()


def generate_repertoire(canvas, monday, settings):
    """
    Description: Draw six numbered, lined repertoire boxes in a 3x2 grid.
    Parameter: Canvas, week-start Monday and journal settings.
    Output: None; adds one landscape-design repertoire page.
    """
    page = Page(canvas, settings, is_landscape=True)
    page.header(
        settings.translate('Repertoire', 'Repertoire'),
        f'{week_title(monday, settings)} | {week_range(monday)}',
    )
    box_gap = 15
    grid_top = 135
    columns = 3
    rows = 2
    number_of_boxes = columns * rows
    box_width = (page.width - 2 * page.margin - (columns - 1) * box_gap) / columns
    box_height = (page.height - page.margin - grid_top - (rows - 1) * box_gap) / rows

    for box_index in range(number_of_boxes):
        row_index, column_index = divmod(box_index, columns)
        box_x = page.margin + column_index * (box_width + box_gap)
        box_y = grid_top + row_index * (box_height + box_gap)

        page.rect(box_x, box_y, box_width, box_height)
        page.text(box_x + 12, box_y + 23, f'{box_index + 1:02d}', 15, True)
        page.line(box_x + 39, box_y + 24, box_x + box_width - 12, box_y + 24, .65, .4)

        # The first line is beside the number; the rest span the card.
        for line_offset in range(45, int(box_height - 11) + 1, 21):
            line_y = box_y + line_offset
            page.line(box_x + 12, line_y, box_x + box_width - 12, line_y, .65, .4)

    page.finish()


def create_practice_inlay(weeks, settings, folder=PRACTICE_DIR):
    """
    Description: Generate each weekly repertoire/tracker PDF in that order.
    Parameter: Iterable of Monday dates, settings and output folder.
    Output: Dictionary mapping week-start dates to PDF paths.
    """
    practice_pdf_paths = {}

    for monday in weeks:
        pdf_path = folder / f'inlay_practice_{week_key(monday)}.pdf'
        canvas = make_canvas(pdf_path, settings, f'Practice {week_key(monday)}')
        generate_repertoire(canvas, monday, settings)
        generate_practice_tracker(canvas, monday, settings)
        canvas.save()
        practice_pdf_paths[monday] = pdf_path

    return practice_pdf_paths
