from .macos_calendar import get_macos_events

async def get_today_events():
    """
    Fetches real events from the macOS Calendar app.
    """
    return get_macos_events()
