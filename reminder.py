
from datetime import time


def get_reminder_settings():
    """Default daily reminder settings."""
    return {
        "enabled": True,
        "reminder_time": time(20, 0),
        "language": "Telugu"
    }


def get_reminder_message(language="Telugu"):
    """Return the daily reminder message."""

    if language == "Telugu":
        return (
            "రైతు లెక్కలు గుర్తుంచుకోండి! 🌱",
            "ఈరోజు మీ ఆదాయ, ఖర్చుల వివరాలు నమోదు చేశారా?"
        )

    return (
        "Remember your farm accounts! 🌱",
        "Have you recorded today's income and expenses?"
    )
