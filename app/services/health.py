from app.database.sqlite_store import initialise_database


def get_system_health() -> dict:
    """Return basic application and local database health."""
    try:
        initialise_database()
        database_status = "SQLite ready"
    except Exception as exc:
        database_status = f"SQLite error: {type(exc).__name__}"

    return {
        "application": "Running",
        "database": database_status,
    }
