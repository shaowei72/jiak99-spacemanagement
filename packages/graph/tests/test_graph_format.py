"""Subject and body the app writes for a booking (SPEC §5.4)."""

from dataclasses import replace

from graph.format import (
    BookingInfo,
    booking_body,
    booking_event,
    booking_subject,
    events_match,
    routes_text,
    ticket_category,
)

TAN_FAMILY = BookingInfo(
    id="b123",
    date="2026-12-01",
    start=660,
    ticket_type="PREMIUM_CT",
    customer="Tan family",
    adults=15,
    children=3,
    routes=("ABDC",),
)


def test_subject_matches_the_spec_example() -> None:
    assert booking_subject(TAN_FAMILY) == "PHE+CT · Tan family · 18 pax · ABDC · 11:00–14:00"


def test_split_group_lists_every_route() -> None:
    info = replace(
        TAN_FAMILY,
        ticket_type="PREMIUM",
        customer="Lee wedding",
        adults=40,
        children=0,
        start=600,
        routes=("ABCD", "DCBA"),
    )
    assert booking_subject(info) == "PHE · Lee wedding · 40 pax · ABCD/DCBA · 10:00–12:00"


def test_route_left_out_until_every_group_has_one() -> None:
    info = replace(TAN_FAMILY, routes=("ABDC", None))
    assert routes_text(info) == ""
    assert booking_subject(info) == "PHE+CT · Tan family · 18 pax · 11:00–14:00"
    assert "Route:" not in booking_body(info)


def test_body_has_the_fixed_layout() -> None:
    info = replace(TAN_FAMILY, contact="Mrs Tan, 9123 4567", notes="  Halal set for 2  ")
    assert booking_body(info) == (
        "Booking: b123   Ticket: Premium Hawker Experience + Chef's Table   Status: confirmed\n"
        "Customer: Tan family   Contact: Mrs Tan, 9123 4567\n"
        "People: 18 (15 adults, 3 children)   Route: ABDC   Times: 11:00–14:00\n"
        "Notes: Halal set for 2"
    )


def test_body_leaves_out_empty_parts() -> None:
    info = replace(TAN_FAMILY, children=0, notes="   ")
    assert booking_body(info) == (
        "Booking: b123   Ticket: Premium Hawker Experience + Chef's Table   Status: confirmed\n"
        "Customer: Tan family\n"
        "People: 15   Route: ABDC   Times: 11:00–14:00"
    )


def test_pasted_rows_start_below_the_notes_label() -> None:
    info = replace(TAN_FAMILY, notes="\tLunch\r\nAdults\t15\r\n")
    assert booking_body(info).endswith("Times: 11:00–14:00\nNotes:\n\tLunch\nAdults\t15")
    several_lines = replace(TAN_FAMILY, notes="Halal set\nNo pork")
    assert booking_body(several_lines).endswith("\nNotes:\nHalal set\nNo pork")


def test_events_match_ignores_only_the_spacing_of_the_body() -> None:
    event = booking_event(replace(TAN_FAMILY, notes="Menu\tPax\nHalal\t2"))
    # As Outlook gives it back after the app wrote it as HTML: other line breaks and spaces.
    read_back = replace(event, body=event.body.replace("\t", " ").replace("\n", "\r\n\r\n"))
    assert events_match(event, read_back)
    assert not events_match(event, replace(read_back, body=read_back.body + " (edited)"))
    assert not events_match(event, replace(event, subject="typed over"))


def test_event_carries_booking_id_category_and_times() -> None:
    info = replace(TAN_FAMILY, ticket_type="TINGKAT")
    event = booking_event(info, event_id="ev-1", created_by="sales@example.com")
    assert event.id == "ev-1"
    assert event.booking_id == "b123"
    assert (event.date, event.start, event.end) == ("2026-12-01", 660, 690)
    assert event.categories == (ticket_category("TINGKAT"),) == ("Tingkat",)
    assert event.created_by == "sales@example.com"
    assert event.subject.startswith("Tingkat · Tan family")
