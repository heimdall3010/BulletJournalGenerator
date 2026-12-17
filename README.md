# Bullet Journal Generator

A modular, profession-focused bullet journal generator built with Python,
ReportLab and pypdf.


![BulletJournalGenerator Preview](BulletJournalGenerator_preview.png)

## Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py                           # 2027, English, A5, portrait-print
python main.py 2028 --lang de --page-size A4
python main.py 2027 --sample 1           # Six pages for January and week 01
python main.py 2027 --no-portrait-print  # True landscape practice pages
python main.py 2027 --no-important-dates
python main.py 2027 --keep-inlays
python main.py 2027 --output custom.pdf
```

Default values are defined in `constants.py`. The output is
`bullet_journal.pdf` or `journal_sample.pdf` for a sample. Intermediate inlays
are created in a temporary directory unless `--keep-inlays` is supplied.

## Layout

The full journal consists of:
- Cover, blank reverse page, portrait annual calendar (3 columns, 4 rows).
- Monthly overview with a bilingual quotation and author, followed by
  monthly goals, events and tasks.
- For each week: Monday-Wednesday, Thursday-Sunday, repertoire boxes,
  then the practice tracker (0-12 hours per piece).

Week dates are calculated with the Gregorian calendar and ISO week numbers.
All weeks intersecting the requested year are included once within that
journal. Leading partial weeks appear in January; remaining weeks belong to
their Monday's month. Consecutive annual journals may share a boundary week.

The 2027 journal has 239 pages (3 introductory pages, 24 monthly pages and
212 weekly/practice pages). Samples omit the three introductory pages.

## Customization

- `constants.py`: language, paper size, rotation, page margin and important dates.
- `quotes.py`: twelve (English, German, author) quotation tuples.
- `helper.py`: shared drawing methods, typography and date functions.
- `page_month.py`, `page_week.py`, `page_practice.py`: spread layouts.
- `page_year_calender.py`: annual calendar grid.

Composer birthday entries are enabled by default; their individual view lists
control where they appear. The latest source has them enabled only in the
monthly overview. To display an entry in the weekly overview as well, add
`"week"` to its view list in `constants.py`. Set `SHOW_IMPORTANT_DATES = False`
or use `--no-important-dates` to suppress configured events.

The original birthday and quotation data are preserved without historical
fact-checking. Review those data and icon licenses before public distribution.
Courier/Courier-Bold are used by default. If you have the original SaxMono
font and permission to use it, place it in `misc/fonts/saxmono.ttf`.

## Printing

A5 and clockwise portrait-print are the defaults. Both practice pages retain
their landscape design but are rotated clockwise by 90 degrees onto portrait
sheets. Use `--no-portrait-print` to output genuine landscape sheets instead.
For portrait-print, select actual size and long-edge duplex; test a small range
on your own printer before printing the complete journal.

## Source structure

```text
main.py                Command-line options and generation pipeline
constants.py           Defaults, localized names and dates
imports.py             Shared third-party imports
structure.py           Project paths and font selection
helper.py              Settings, calendar functions and PDF drawing methods
quotes.py              Monthly quotations
page_front.py          Cover and blank reverse
page_year_calender.py  Annual calendar (original filename retained)
page_month.py          Monthly overview and plan
page_week.py           Weekly planning
page_practice.py       Repertoire and practice tracker
page_merge.py          Merging and calendar bookmarks
icons/                 Original optional icon assets
requirements.txt       Runtime dependencies
```

## Author

Deniz Inan
