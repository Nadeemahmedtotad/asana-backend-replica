from .base import *

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",  # TEMP
        "NAME": BASE_DIR / "db.sqlite3",
    }
}
