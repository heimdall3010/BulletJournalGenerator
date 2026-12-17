"""One bilingual composer quotation for each month."""

# (English, German, Author)
QUOTES = [
    (
        'Melody is the essence of music.',
        'Die Melodie ist das Wesen der Musik.',
        'Wolfgang Amadeus Mozart',
    ),
    (
        'Simplicity is the final achievement.',
        'Einfachheit ist die höchste Vollendung.',
        'Frédéric Chopin',
    ),
    (
        'Thus we seek to adorn and beautify our lives.',
        'So suchen wir uns das Leben zu zieren und zu verschönern.',
        'Fanny Mendelssohn Hensel',
    ),
    (
        'For he lives while he is creating.',
        'Denn er lebt, während er schafft.',
        'Johannes Brahms',
    ),
    (
        'Inspiration is a guest who does not like to visit the idle.',
        'Die Inspiration ist ein Gast, der die Müßigen nicht gerne besucht.',
        'Pyotr Ilyich Tchaikovsky',
    ),
    (
        'Practising art is a large part of who I am; '
        'it is the air I breathe.',
        'Die Ausübung der Kunst ist ja ein großer Teil meines Ichs, '
        'es ist mir die Luft, in der ich atme.',
        'Clara Schumann',
    ),
    (
        'Wasting time is one of the worst faults of the world.',
        'Zeitverschwendung ist einer der schlimmsten Fehler der Welt.',
        'Franz Liszt',
    ),
    (
        'Music remains for all time the finest means of expression we have.',
        'Musik bleibt für alle Zeit unser schönstes Ausdrucksmittel.',
        'Claude Debussy',
    ),
    (
        'Yet, art is a beautiful gift.',
        'Doch die Kunst ist ein schönes Geschenk.',
        'Clara Schumann',
    ),
    (
        'Do not merely practice your art, but force your way into its secrets.',
        'Übe nicht allein die Kunst, sondern dringe auch in ihr Inneres.',
        'Ludwig van Beethoven',
    ),
    (
        'After a few lessons, I composed variations, dances and little rondos.',
        'Nach kurzem Unterrichte komponierte ich Variationen, Tänze, kleine Rondos.',
        'Emilie Mayer',
    ),
    (
        'The glory of God and the recreation of the soul.',
        'Die Ehre Gottes und die Erquickung des Gemüts.',
        'Johann Sebastian Bach',
    ),
]


def monthly_quote(month, lang):
    """
    Description: Select a monthly quotation and its author.
    Parameter: month (1-12) and lang ('en' or 'de').
    Output: Tuple containing the localized quotation and author name.
    """
    if not 1 <= month <= 12:
        raise ValueError('Month must be between 1 and 12.')
    if lang not in ('en', 'de'):
        raise ValueError("Language must be 'en' or 'de'.")

    english_quote, german_quote, author = QUOTES[month - 1]
    quotation = german_quote if lang == 'de' else english_quote
    return quotation, author
