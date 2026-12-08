from app.database.sqlite_store import initialise_database, record_event, get_connection


def test_database_initialises_and_records_event():
    initialise_database()
    record_event("TEST", "Foundation test event")
    with get_connection() as connection:
        row = connection.execute(
            "SELECT event_type, message FROM system_events ORDER BY id DESC LIMIT 1"
        ).fetchone()
    assert row["event_type"] == "TEST"
    assert row["message"] == "Foundation test event"
