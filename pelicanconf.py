AUTHOR = "Ali Fallahi"
SITENAME = "Ali Fallahi"
SITEURL = "https://alifallahi.github.io"

PATH = "content"
TIMEZONE = "Europe/London"
DEFAULT_LANG = "en"

DISPLAY_PAGES_ON_MENU = True
DEFAULT_PAGINATION = 10


# ---- Theme: Reflex ----
from pelican.themes import reflex
THEME = reflex.path()

SITETITLE = "Ali Fallahi"
SITESUBTITLE = "AI UX research · Web design · Trust in AI"
SITEDESCRIPTION = ("Ali Fallahi writes about AI UX research, accessible web design, AI search and "
                   "trust in AI and robots, drawing on a PhD in human-robot interaction (HRI).")

STATIC_PATHS = ["images"]
SITELOGO = "https://alifallahi.github.io/images/profile.png"
FAVICON = "/images/profile.png"

MAIN_MENU = True
MENUITEMS = (
    ("Archives", "/archives.html"),
    ("Categories", "/categories.html"),
    ("Tags", "/tags.html"),
)

LINKS = (
    ("Personal website (CV)", "https://sites.google.com/view/alifallahi"),
)

SOCIAL = (
    ("linkedin", "https://www.linkedin.com/in/ali-fallahi/"),
    ("github", "https://github.com/alifallahi"),
)

THEME_COLOR = "light"
THEME_COLOR_AUTO_DETECT_BROWSER_PREFERENCE = True
THEME_COLOR_ENABLE_USER_OVERRIDE = True

OG_LOCALE = "en_GB"
COPYRIGHT_YEAR = 2026
COPYRIGHT_NAME = "Ali Fallahi"
CC_LICENSE = {}

from pathlib import Path

STATIC_PATHS = ["images", "extra"]

EXTRA_PATH_METADATA = {
    "extra/custom.css": {"path": "static/custom.css"},
}

CUSTOM_CSS = "static/custom.css"
