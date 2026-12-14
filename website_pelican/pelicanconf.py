AUTHOR = 'L. Manoilescu'
SITENAME = 'Morris and Me'
SITEURL = "https://lmanoilescu.github.io/Morris_and_Me"

DELETE_OUTPUT_DIRECTORY = True
PATH = "content"
STATIC_PATHS = ['images']

TIMEZONE = 'America/Toronto'

DEFAULT_LANG = 'English'

# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Menu
DISPLAY_CATEGORIES_ON_MENU = False
MENUITEMS = (
<<<<<<< HEAD
    ('Home', 'https://lmanoilescu.github.io/Morris_and_Me'),
    ('Content Analysis', 'https://lmanoilescu.github.io/Morris_and_Me/content_analysis'),
    ('Process Notes', 'https://lmanoilescu.github.io/Morris_and_Me/process_notes'),
    ('Further Readings', 'https://lmanoilescu.github.io/Morris_and_Me/further_readings'),
    ('Unessay', 'https://lmanoilescu.github.io/Morris_and_Me/unessay'),
=======
    ('Home', './'),
    ('Content Analysis', './content_analysis'),
    ('Process Notes', './process_notes'),
    ('Further Readings', './further_readings'),
    ('Unessay', './unessay'),
>>>>>>> ef2e007f4c125a280ccbe7925c7b9e1e24de5118
)

# Blogroll
LINKS = [
    ("Pelican", "https://getpelican.com/"),
    ("Python.org", "https://www.python.org/"),
    ("Jinja2", "https://palletsprojects.com/p/jinja/"),
]

DEFAULT_PAGINATION = False

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True
