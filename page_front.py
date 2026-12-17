"""Create the cover and its blank reverse page."""

from helper import Page, make_canvas
from structure import FRONT_PDF


def create_front_page(year, settings, path=FRONT_PDF):
    """
    Description: Generate the journal cover and a blank second page.
    Parameter: year, journal settings and output path.
    Output: None; writes a two-page PDF.
    """
    canvas = make_canvas(path, settings, 'Musician’s Bullet Journal')
    page = Page(canvas, settings)
    center_x = page.width / 2

    page.text(center_x, 275, settings.translate("Musician's", 'Musiker'),
              24, True, 'center')
    page.text(center_x, 307, 'Bullet Journal', 24, True, 'center')
    page.line(center_x - 110, 329, center_x + 110, 329)
    page.text(center_x, 365, year, 19, align='center')
    page.text(
        center_x,
        401,
        settings.translate(
            'Planning | Practice | Repertoire', 'Planung | Üben | Repertoire'
        ),
        11,
        align='center',
        grey=.35,
    )

    page.finish()

    # Reserve the reverse of the cover for duplex printing.
    canvas.showPage()
    canvas.save()
