"""Small source fixture for planning tasks; no web server or external dependencies."""

INCIDENTS = [
    {"id": 1, "title": "Upload unavailable", "status": "open"},
    {"id": 2, "title": "Slow search", "status": "resolved"},
]


def list_incidents():
    return list(INCIDENTS)
