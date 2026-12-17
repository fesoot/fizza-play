"""Settings and constants."""

FILE_USERS = "users.json"
FILE_COMPUTERS = "computers.json"
FILE_HISTORY = "history.json"
FILE_ADMIN = "admin.json"
FILE_LOG = "log.txt"

# Demo time: 1 game hour = 3 real seconds.
# So the night tariff (8 hours) lasts 8 * 3 = 24 seconds.
SECONDS_PER_HOUR = 3

# Admin password on the first run (only its hash is stored in a file).
# It can be changed in the admin panel.
DEFAULT_ADMIN_PASSWORD = "1234"

COMPUTERS = {
    "Стандарт": ["ПК-1", "ПК-2", "ПК-3", "ПК-4"],
    "ВИП": ["ВИП-1", "ВИП-2"],
    "Буткемп": ["Буткемп-1"]
}

TARIFFS = {
    "1": {"name": "Час", "price": 200, "hours": 1, "adult": False},
    "2": {"name": "3 часа", "price": 500, "hours": 3, "adult": False},
    "3": {"name": "Ночь", "price": 800, "hours": 8, "adult": True}
}

ZONE_MULTIPLIER = {
    "Стандарт": 1.0,
    "ВИП": 1.5,
    "Буткемп": 2.0
}

BANNER = r"""
███████╗██╗███████╗███████╗ █████╗     ██████╗ ██╗      █████╗ ██╗   ██╗
██╔════╝██║╚══███╔╝╚══███╔╝██╔══██╗    ██╔══██╗██║     ██╔══██╗╚██╗ ██╔╝
█████╗  ██║  ███╔╝   ███╔╝ ███████║    ██████╔╝██║     ███████║ ╚████╔╝ 
██╔══╝  ██║ ███╔╝   ███╔╝  ██╔══██║    ██╔═══╝ ██║     ██╔══██║  ╚██╔╝  
██║     ██║███████╗███████╗██║  ██║    ██║     ███████╗██║  ██║   ██║   
╚═╝     ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝    ╚═╝     ╚══════╝╚═╝  ╚═╝   ╚═╝   
"""
