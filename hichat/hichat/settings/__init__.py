from split_settings.tools import include

settings = [
    "settings.py",
    "drf.py",
    "db_settings.py",
]

include(*settings)