"""Project paths and font selection."""

from pathlib import Path
from imports import pdfmetrics, TTFont

ROOT_DIR = Path(__file__).resolve().parent
FONT_FILE_PATH = ROOT_DIR / 'misc' / 'fonts' / 'saxmono.ttf'
ICONS_FOLDER_PATH = ROOT_DIR / 'icons'
FRONT_PDF = ROOT_DIR / 'inlay_front' / 'inlay_front_page.pdf'
YEAR_CALENDAR_PDF = ROOT_DIR / 'inlay_front' / 'inlay_year_calendar.pdf'
MONTH_DIR = ROOT_DIR / 'inlay_month'
WEEK_DIR = ROOT_DIR / 'inlay_week'
PRACTICE_DIR = ROOT_DIR / 'inlay_practice'
OUTPUT_PDF = ROOT_DIR / 'bullet_journal.pdf'

# Use the original font when available locally; otherwise use PDF standard fonts.
FONT = 'Courier'
BOLD_FONT = 'Courier-Bold'
if FONT_FILE_PATH.is_file():
    pdfmetrics.registerFont(TTFont('CustomFont', str(FONT_FILE_PATH)))
    FONT = 'CustomFont'
    BOLD_FONT = FONT
