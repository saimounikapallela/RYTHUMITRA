
from datetime import datetime, time


def get_reminder_settings():
    """Return the default daily reminder settings."""
    return {
        "enabled": True,
        "reminder_time": time(20, 0),
        "language": "Telugu"
    }


def get_reminder_message(language="Telugu"):
    """Return the farmer's daily reminder message."""

    if language == "Telugu":
        return (
            "రైతు లెక్కలు గుర్తుంచుకోండి! 🌱",
            "ఈరోజు మీ ఆదాయ, ఖర్చుల వివరాలు నమోదు చేశారా?"
        )

    return (
        "Remember your farm accounts! 🌱",
        "Have you recorded today's income and expenses?"
    )


def is_reminder_time(reminder_time):
    """Check whether the current time matches the reminder time."""
    now = datetime.now()
    return (
        now.hour == reminder_time.hour
        and now.minute == reminder_time.minute
    )
