_TIMEZONE = "US/Eastern"


def set_timezone(tz_name: str):
    """Set the timezone for the lineup optimizer."""
    global _TIMEZONE
    _TIMEZONE = tz_name


def get_timezone() -> str:
    """Get the current timezone."""
    return _TIMEZONE
