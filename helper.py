"""Calendar utilities, localized settings and shared PDF drawing methods."""

from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path

import constants as config
from imports import A4, A5, Canvas, pdfmetrics
from structure import BOLD_FONT, FONT, ICONS_FOLDER_PATH


@dataclass(frozen=True)
class Settings:
    """Language, paper format, event visibility and print orientation."""

    lang: str = config.LANG
    page_size: str = config.PAGE_SIZE
    show_dates: bool = config.SHOW_IMPORTANT_DATES
    portrait_print: bool = config.PORTRAIT_PRINT

    def __post_init__(self):
        """
        Description: Validate language and paper format.
        Parameter: None (uses instance settings).
        Output: None; raises ValueError for unsupported settings.
        """
        if self.lang not in ('en', 'de'):
            raise ValueError("Language must be 'en' or 'de'.")
        if self.page_size not in ('A4', 'A5'):
            raise ValueError("Page size must be 'A4' or 'A5'.")

    @property
    def size(self):
        """
        Description: Resolve the selected portrait paper dimensions.
        Parameter: None (uses page_size).
        Output: Width and height in PDF points.
        """
        return {'A4': A4, 'A5': A5}[self.page_size]

    @property
    def scale(self):
        """
        Description: Calculate the scale relative to the A4 design.
        Parameter: None (uses size).
        Output: Numeric scale factor.
        """
        return self.size[0] / A4[0]

    @property
    def months(self):
        """
        Description: Select the localized month names.
        Parameter: None (uses lang).
        Output: List of twelve month names.
        """
        return config.MONTH_NAMES_DE if self.lang == 'de' else config.MONTH_NAMES_EN

    @property
    def weekdays(self):
        """
        Description: Select the localized weekday abbreviations.
        Parameter: None (uses lang).
        Output: List of seven weekday names, starting with Monday.
        """
        return (
            config.WEEKDAY_NAMES_DE
            if self.lang == 'de'
            else config.WEEKDAY_NAMES_EN
        )

    def translate(self, english, german):
        """
        Description: Select a string for the configured language.
        Parameter: english and german are the two localized strings.
        Output: Selected string.
        """
        return german if self.lang == 'de' else english

    def t(self, en, de):
        """
        Description: Backward-compatible alias for translate().
        Parameter: en and de are the English and German strings.
        Output: Selected string.
        """
        return self.translate(en, de)


def weeks_in_year(year):
    """
    Description: Find each Monday-Sunday week intersecting the given year.
    Parameter: year is the Gregorian calendar year (2-9998).
    Output: Iterator of Monday dates in chronological order.
    """
    if not 2 <= year <= 9998:
        raise ValueError('Year must be between 2 and 9998.')

    first_day = date(year, 1, 1)
    last_day = date(year, 12, 31)
    monday = first_day - timedelta(days=first_day.weekday())

    while monday <= last_day:
        yield monday
        monday += timedelta(days=7)


def week_key(monday):
    """
    Description: Build an unambiguous ISO week identifier.
    Parameter: monday is the start date of the week.
    Output: String such as '2027-W01'.
    """
    iso_week = monday.isocalendar()
    return f'{iso_week.year}-W{iso_week.week:02d}'


def week_month(monday, year):
    """
    Description: Assign a week to its journal month without duplication.
    Parameter: monday is the start date; year is the journal year.
    Output: Month number (1-12); a leading partial week belongs to January.
    """
    return 1 if monday.year < year else monday.month


def week_title(monday, settings):
    """
    Description: Create a localized header with the ISO week and year.
    Parameter: monday is the week start; settings selects the language.
    Output: Formatted week title.
    """
    iso_week = monday.isocalendar()
    week_label = settings.translate('Week', 'KW')
    return f'{week_label} {iso_week.week:02d} | {iso_week.year}'


def week_range(monday):
    """
    Description: Format the Monday-Sunday date range.
    Parameter: monday is the week start date.
    Output: Formatted date-range string.
    """
    sunday = monday + timedelta(days=6)
    return f'{monday:%d.%m.%Y} - {sunday:%d.%m.%Y}'


def important_dates(current_date, view, settings):
    """
    Description: Find configured events for a date and calendar view.
    Parameter: current_date, view ('month' or 'week') and settings.
    Output: List of (event name, icon filename) pairs with anniversaries.
    """
    if not settings.show_dates:
        return []

    matching_events = []
    for (
        event_day,
        event_month,
        event_name,
        icon_filename,
        reference_year,
        enabled_views,
    ) in config.IMPORTANT_DATES:
        if (event_day, event_month) != (current_date.day, current_date.month):
            continue
        if view not in enabled_views:
            continue
        if reference_year != '' and current_date.year >= reference_year:
            event_name += f' {current_date.year - reference_year}'

        matching_events.append((event_name, icon_filename))

    return matching_events


def make_canvas(path, settings, title):
    """
    Description: Open a compressed PDF canvas and set document metadata.
    Parameter: path is the output path; settings and title configure the PDF.
    Output: ReportLab Canvas instance.
    """
    pdf_path = Path(path)
    pdf_path.parent.mkdir(parents=True, exist_ok=True)

    canvas = Canvas(str(pdf_path), pagesize=settings.size, pageCompression=1)
    canvas.setTitle(title)
    canvas.setAuthor('Deniz Inan')
    return canvas


class Page:
    """Draw using top-left A4 design coordinates, scaled for A4 or A5."""

    def __init__(self, canvas, settings, is_landscape=False):
        """
        Description: Set sheet dimensions, scale and orientation.
        Parameter: canvas, journal settings and landscape-layout flag.
        Output: Configured Page instance; landscape content is rotated
                clockwise when portrait_print is enabled.
        """
        self.canvas = canvas
        self.settings = settings
        self.scale_factor = settings.scale
        self.margin = config.PAGE_MARGIN

        paper_width, paper_height = settings.size

        if is_landscape:
            self.width = paper_height / self.scale_factor
            self.height = paper_width / self.scale_factor
        else:
            self.width = paper_width / self.scale_factor
            self.height = paper_height / self.scale_factor

        if is_landscape and not settings.portrait_print:
            canvas.setPageSize((paper_height, paper_width))
        else:
            canvas.setPageSize((paper_width, paper_height))

        canvas.saveState()
        if is_landscape and settings.portrait_print:
            canvas.translate(0, paper_height)
            canvas.rotate(-90)

        canvas.scale(self.scale_factor, self.scale_factor)

    def text(self, x, y, value, size=12, bold=False, align='left', grey=0):
        """
        Description: Draw text at a top-origin baseline.
        Parameter: x/y coordinates, value, font size, bold, alignment and grey.
        Output: None.
        """
        self.canvas.setFillGray(grey)
        self.canvas.setFont(BOLD_FONT if bold else FONT, size)

        draw_text = {
            'left': self.canvas.drawString,
            'center': self.canvas.drawCentredString,
            'right': self.canvas.drawRightString,
        }[align]
        draw_text(x, self.height - y, str(value))
        self.canvas.setFillGray(0)

    def line(self, x1, y1, x2, y2, grey=.35, weight=.55):
        """
        Description: Draw a line between two top-origin coordinates.
        Parameter: Endpoints, grey intensity and line weight.
        Output: None.
        """
        self.canvas.setStrokeGray(grey)
        self.canvas.setLineWidth(weight)
        self.canvas.line(x1, self.height - y1, x2, self.height - y2)

    def rect(self, x, y, width, height, grey=.4, weight=.55):
        """
        Description: Draw an unfilled rectangle from its upper-left corner.
        Parameter: x/y coordinates, width, height, grey and line weight.
        Output: None.
        """
        self.canvas.setStrokeGray(grey)
        self.canvas.setLineWidth(weight)
        self.canvas.rect(x, self.height - y - height, width, height, stroke=1, fill=0)

    def header(self, title, subtitle=None, centered=False):
        """
        Description: Draw the compact page heading and divider.
        Parameter: Title, optional subtitle and centered alignment flag.
        Output: None.
        """
        title_x = self.width / 2 if centered else self.margin
        alignment = 'center' if centered else 'left'
        self.text(title_x, 78, title, 17, True, alignment)

        if subtitle:
            self.text(title_x, 94, subtitle, 10, align=alignment, grey=.35)

        divider_y = 104 if subtitle else 88
        self.line(self.margin, divider_y, self.width - self.margin, divider_y)

    def wrapped(self, value, width, size=11):
        """
        Description: Wrap text to the available horizontal space.
        Parameter: Text value, available width and font size.
        Output: List of fitted text lines.
        """
        if width <= 0:
            raise ValueError('Text width must be positive.')

        wrapped_lines = []
        current_line = ''

        for word in str(value).split():
            proposed_line = f'{current_line} {word}'.strip()
            if pdfmetrics.stringWidth(proposed_line, FONT, size) <= width:
                current_line = proposed_line
                continue

            if current_line:
                wrapped_lines.append(current_line)
                current_line = ''

            # Split exceptionally long words instead of drawing past the margin.
            for character in word:
                proposed_line = current_line + character
                if current_line and pdfmetrics.stringWidth(
                    proposed_line, FONT, size
                ) > width:
                    wrapped_lines.append(current_line)
                    current_line = character
                else:
                    current_line = proposed_line

        if current_line:
            wrapped_lines.append(current_line)

        return wrapped_lines

    def event_layout(self, event_name, icon_filename, width, size=9):
        """
        Description: Prepare the icon, wrapped lines and height of an event.
        Parameter: Event name, icon filename, available width and font size.
        Output: (icon path or None, text lines, height in design points).
        """
        icon_path = ICONS_FOLDER_PATH / icon_filename if icon_filename else None
        if icon_path is not None and not icon_path.is_file():
            icon_path = None

        text_width = width - 13 if icon_path else width
        text_lines = self.wrapped(event_name, text_width, size)
        event_height = max(1, len(text_lines)) * 12
        return icon_path, text_lines, event_height

    def event(self, x, y, event_name, icon_filename, width, size=9):
        """
        Description: Draw a calendar event with an optional icon and wrapping.
        Parameter: x/y coordinates, event name, icon, width and font size.
        Output: Vertical space consumed by the event.
        """
        icon_path, text_lines, event_height = self.event_layout(
            event_name, icon_filename, width, size
        )
        text_x = x
        if icon_path:
            self.canvas.drawImage(
                str(icon_path),
                x,
                self.height - y - 1,
                10,
                10,
                preserveAspectRatio=True,
                mask='auto',
            )
            text_x += 13

        for line_index, text_line in enumerate(text_lines):
            self.text(text_x, y + line_index * 12, text_line, size)

        return event_height

    def finish(self):
        """
        Description: Restore the drawing state and finalize the current page.
        Parameter: None.
        Output: None.
        """
        self.canvas.restoreState()
        self.canvas.showPage()
