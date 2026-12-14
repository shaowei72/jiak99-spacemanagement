"""Bookings made before SPEC v0.9 keep the old rules until they are changed (SPEC §2 "Bookings made
under earlier rules"): a Classic stays 1 h on its old route; a change of date, time, ticket or
headcount re-checks it like a new booking, and then it takes the new rules."""

from typing import Any

from alembic import command
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text

from engine.rules import OLD_RULE_SET, RULE_SET
from graph.fake import FakeGateway
from jiak_api import models
from jiak_api.clock import Now
from jiak_api.db import Database
from jiak_api.main import create_app
from jiak_api.migrate import alembic_config, upgrade_to_latest

DATE = "2026-12-01"
TODAY = Now(today="2026-11-07", minute=8 * 60)


def old_booking(
    database: Database, start: int, route: str, *, pinned: bool = False, adults: int = 6
) -> str:
    """A Classic booked before v0.9 (1 h), stored as the migration leaves it."""
    with database.make_session() as db:
        booking = models.Booking(
            customer=models.Customer(name="Lee family"),
            date=DATE,
            start=start,
            ticket_type="CLASSIC",
            adults=adults,
            children=0,
            notes="",
            created_by="test",
            rule_set=OLD_RULE_SET,
        )
        booking.sessions.append(
            models.Session(
                date=DATE,
                start=start,
                ticket_type="CLASSIC",
                adults=adults,
                children=0,
                route=route,
                pinned=pinned,
            )
        )
        db.add(booking)
        db.commit()
        return booking.id


def day_sessions(client: TestClient) -> list[dict[str, Any]]:
    day = client.get(f"/api/days/{DATE}").json()
    return [s for b in day["bookings"] for s in b["sessions"]]


def test_migration_marks_existing_bookings_as_old(database_url: str) -> None:
    command.upgrade(alembic_config(database_url), "5e2a9c41b7d0")  # before rule sets
    engine = create_engine(database_url)
    with engine.begin() as connection:
        connection.execute(text("INSERT INTO customers (id, name) VALUES ('c1', 'Lee family')"))
        connection.execute(
            text(
                "INSERT INTO bookings (id, customer_id, date, start, ticket_type, adults, "
                "children, status, notes, created_by, outlook_note, created_at, updated_at) "
                "VALUES ('b1', 'c1', '2026-12-01', 720, 'CLASSIC', 6, 0, 'confirmed', '', "
                "'test', '', :at, :at)"
            ),
            {"at": "2026-12-10 08:00:00+00:00"},
        )
    upgrade_to_latest(database_url)
    with engine.connect() as connection:
        rule_set = connection.execute(text("SELECT rule_set FROM bookings")).scalar_one()
    engine.dispose()
    assert rule_set == OLD_RULE_SET


def test_old_classic_keeps_its_hour_and_its_route(database: Database) -> None:
    calendar = FakeGateway()
    client = TestClient(create_app(database, clock=lambda: TODAY, gateway=calendar))
    booking_id = old_booking(database, 20 * 60, "AB", pinned=True)

    # The day still plans: under the new rules a Classic can't start at 20:00 or take "AB".
    assert client.post(f"/api/days/{DATE}/allocate").status_code == 200
    [session] = day_sessions(client)
    assert (session["route"], session["pinned"]) == ("AB", True)
    assert client.get(f"/api/bookings/{booking_id}").json()["ruleSet"] == OLD_RULE_SET
    assert "20:00–21:00" in client.get(f"/ops?date={DATE}").text

    # Ops may pin it to another old route, but not to a new one.
    pin = f"/api/sessions/{session['id']}/pin"
    assert client.patch(pin, json={"route": "DA"}).status_code == 200
    assert client.patch(pin, json={"route": "DAD"}).status_code == 409

    # Outlook shows the 1 h stay.
    client.patch(f"/api/bookings/{booking_id}", json={"notes": "Birthday"})
    [event] = calendar.events.values()
    assert event.subject.endswith("20:00–21:00")


def test_notes_keep_the_old_rules_but_a_new_headcount_takes_the_new_ones(
    database: Database,
) -> None:
    calendar = FakeGateway()
    client = TestClient(create_app(database, clock=lambda: TODAY, gateway=calendar))
    booking_id = old_booking(database, 12 * 60, "AB")

    notes_only = client.patch(f"/api/bookings/{booking_id}", json={"notes": "Window seats"})
    assert notes_only.status_code == 200
    assert notes_only.json()["ruleSet"] == OLD_RULE_SET
    assert notes_only.json()["sessions"][0]["route"] == "AB"
    assert only_subject(calendar).endswith("12:00–13:00")

    more_people = client.patch(f"/api/bookings/{booking_id}", json={"adults": 8})
    assert more_people.status_code == 200
    assert more_people.json()["ruleSet"] == RULE_SET
    [session] = more_people.json()["sessions"]
    assert session["route"] != "AB"  # a fresh group, planned with the new routes
    assert only_subject(calendar).endswith("12:00–13:30")


def test_moving_an_old_classic_past_19_30_is_refused(database: Database) -> None:
    """Moving it re-checks it like a new booking: a 1.5 h Classic can't start at 20:00."""
    client = TestClient(create_app(database, clock=lambda: TODAY))
    booking_id = old_booking(database, 12 * 60, "AD")
    response = client.patch(f"/api/bookings/{booking_id}", json={"start": "20:00"})
    assert response.status_code == 409
    assert client.get(f"/api/bookings/{booking_id}").json()["ruleSet"] == OLD_RULE_SET


def only_subject(calendar: FakeGateway) -> str:
    [event] = calendar.events.values()
    return event.subject
