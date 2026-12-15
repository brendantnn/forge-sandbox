"""Small source fixture for planning tasks; no web server or external dependencies."""

INCIDENTS = [
    {"id": 1, "title": "Upload unavailable", "status": "open"},
    {"id": 2, "title": "Slow search", "status": "resolved"},
]


def list_incidents(status=None):
    if status is None:
        return list(INCIDENTS)
    if not isinstance(status, str):
        raise ValueError("unsupported status")
    status_value = status.casefold()
    if status_value not in ["open", "resolved"]:
        raise ValueError("unsupported status")
    return [incident.copy() for incident in INCIDENTS if incident.get("status", "").casefold() == status_value]
