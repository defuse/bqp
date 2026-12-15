AUTHOR = 'Taylor Hornby'
SITENAME = 'BQP'
SITEURL = 'https://bqp.io'

# Only render-publish.sh writes www/ and enables Disqus.
OUTPUT_PATH = '../preview/'
RELATIVE_URLS = True
DISQUS_SITENAME = None
DELETE_OUTPUT_DIRECTORY = True

PATH = 'content'
STATIC_PATHS = ['images']
THEME = './themes/taylor'

TIMEZONE = 'America/Edmonton'
DEFAULT_LANG = 'en'
DEFAULT_DATE_FORMAT = "%A, %B %d, %Y"

# The index already lists every article.
DEFAULT_PAGINATION = False

FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

MARKDOWN = {
  'extension_configs': {
    'markdown.extensions.toc': {
      'title': 'Table of contents:'
    },
    'markdown.extensions.codehilite': {'css_class': 'highlight'},
    'markdown.extensions.extra': {},
    'markdown.extensions.meta': {},
  },
  'output_format': 'html5',
}
