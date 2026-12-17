"""Journal defaults, translations and configurable calendar events."""

LANG = "en"

DEFAULT_YEAR = 2027
PAGE_SIZE = "A5"
SHOW_IMPORTANT_DATES = True
PORTRAIT_PRINT = True
PAGE_MARGIN = 68

WEEKDAY_NAMES_DE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
MONTH_NAMES_DE = [
    "Januar",
    "Februar",
    "März",
    "April",
    "Mai",
    "Juni",
    "Juli",
    "August",
    "September",
    "Oktober",
    "November",
    "Dezember",
]

WEEKDAY_NAMES_EN = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTH_NAMES_EN = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]

# Default-language aliases retained for compatibility.
if LANG == "de":
    WEEKDAY_NAMES = WEEKDAY_NAMES_DE
    MONTH_NAMES = MONTH_NAMES_DE

if LANG == "en":
    WEEKDAY_NAMES = WEEKDAY_NAMES_EN
    MONTH_NAMES = MONTH_NAMES_EN

# Entries: [day, month, event name, icon filename, reference year, visible views].
IMPORTANT_DATES = [
    # Composer birthdays
    [2, 1, "Dowloand", "cake.png", 1563, ["month"]],
    [6, 1, "Scriabin", "cake.png", 1872, ["month"]],
    [27, 1, "Mozart", "cake.png", 1756, ["month"]],
    [31, 1, "Schubert", "cake.png", 1797, ["month"]],
    [3, 2, "Felix Mendelssohn", "cake.png", 1756, ["month"]],
    [23, 2, "Händel", "cake.png", 1685, ["month"]],
    [1, 3, "Chopin", "cake.png", 1810, ["month"]],
    [4, 3, "Vivaldi", "cake.png", 1678, ["month"]],
    [7, 3, "Ravel", "cake.png", 1875, ["month"]],
    [31, 3, "Haydn", "cake.png", 1732, ["month"]],
    [31, 3, "Bach", "cake.png", 1685, ["month"]],
    [18, 3, "Rimsky-Korsakov", "cake.png", 1844, ["month"]],
    [1, 4, "Rachmaninoff", "cake.png", 1873, ["month"]],
    [23, 4, "Leoncavallo", "cake.png", 1857, ["month"]],
    [7, 5, "Brahms", "cake.png", 1833, ["month"]],
    [12, 5, "Fauré", "cake.png", 1845, ["month"]],
    [14, 5, "Mayer", "cake.png", 1812, ["month"]],
    [17, 5, "Satie", "cake.png", 1866, ["month"]],
    [22, 5, "Wagner", "cake.png", 1813, ["month"]],
    [2, 6, "Gluck", "cake.png", 1714, ["month"]],
    [8, 6, "Robert Schumann", "cake.png", 1810, ["month"]],
    [15, 6, "Grieg", "cake.png", 1843, ["month"]],
    [17, 6, "Strawinsky", "cake.png", 1882, ["month"]],
    [7, 7, "Mahler", "cake.png", 1860, ["month"]],
    [22, 8, "Debussy", "cake.png", 1862, ["month"]],
    [6, 9, "Leonarda", "cake.png", 1620, ["month"]],
    [13, 9, "Clara Schumann", "cake.png", 1819, ["month"]],
    [25, 9, "Schostakowitsch", "cake.png", 1975, ["month"]],
    [9, 10, "Saint-Saëns", "cake.png", 1835, ["month"]],
    [10, 10, "Verdi", "cake.png", 1813, ["month"]],
    [22, 10, "Liszt", "cake.png", 1811, ["month"]],
    [27, 10, "Paganini", "cake.png", 1782, ["month"]],
    [6, 11, "Tschaikowski", "cake.png", 1893, ["month"]],
    [14, 11, "Fanny Mendelssohn", "cake.png", 1805, ["month"]],
    [21, 11, "Tárrega", "cake.png", 1852, ["month"]],
    [27, 11, "Cozzolani", "cake.png", 1602, ["month"]],
    [17, 12, "Beethoven", "cake.png", 1858, ["month"]],
    [22, 12, "Puccini", "cake.png", 1858, ["month"]],
]
