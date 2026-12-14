"""Fixed business rules (SPEC §2). These never change while the app runs.

Times are minutes since midnight, e.g. 9 * 60 = 540 means 09:00.
"""

from collections.abc import Mapping
from itertools import permutations
from typing import Final, Literal

# Ticket types are identified by short, stable codes. Codes are what gets stored and compared;
# the names below are only for display, so products can be renamed without breaking data.
TicketType = Literal["TINGKAT", "CLASSIC", "CLASSIC_CT", "PREMIUM", "PREMIUM_CT"]

# Shortest first. This order is also the final tie-break between otherwise equal alternatives.
TICKET_TYPES: Final[tuple[TicketType, ...]] = (
    "TINGKAT",
    "CLASSIC",
    "CLASSIC_CT",
    "PREMIUM",
    "PREMIUM_CT",
)

# How long each ticket stays, under the current rules (SPEC v0.9). See RULE_SET below for
# bookings made under earlier rules.
TICKET_MINUTES: Final[Mapping[TicketType, int]] = {
    "TINGKAT": 30,
    "CLASSIC": 90,
    "CLASSIC_CT": 90,
    "PREMIUM": 120,
    "PREMIUM_CT": 180,
}

# Full product names, for screens.
TICKET_NAMES: Final[Mapping[TicketType, str]] = {
    "TINGKAT": "Tingkat Meals",
    "CLASSIC": "Classic Hawker Experience",
    "CLASSIC_CT": "Classic Hawker Experience + Chef's Table",
    "PREMIUM": "Premium Hawker Experience",
    "PREMIUM_CT": "Premium Hawker Experience + Chef's Table",
}

# Short labels, for boards, Outlook subjects and one-line messages to sales (CT = Chef's Table).
TICKET_SHORT_NAMES: Final[Mapping[TicketType, str]] = {
    "TINGKAT": "Tingkat",
    "CLASSIC": "CHE",
    "CLASSIC_CT": "CHE+CT",
    "PREMIUM": "PHE",
    "PREMIUM_CT": "PHE+CT",
}

# What each ticket includes, used to avoid suggesting downgrades (SPEC §4.4).
# Tingkat is level 0, so it is never offered instead of another ticket.
TICKET_LEVEL: Final[Mapping[TicketType, int]] = {
    "TINGKAT": 0,
    "CLASSIC": 1,
    "CLASSIC_CT": 1,
    "PREMIUM": 2,
    "PREMIUM_CT": 2,
}
TICKET_HAS_CHEFS_TABLE: Final[Mapping[TicketType, bool]] = {
    "TINGKAT": False,
    "CLASSIC": False,
    "CLASSIC_CT": True,
    "PREMIUM": False,
    "PREMIUM_CT": True,
}


def is_downgrade(asked: TicketType, offered: TicketType) -> bool:
    """True if `offered` gives the customer less than `asked`: a lower level or no Chef's Table.

    Classic + Chef's Table and Premium are each a downgrade of the other (one loses the Chef's
    Table, the other loses the Premium level). Tingkat is a downgrade of every other ticket.
    """
    lower_level = TICKET_LEVEL[offered] < TICKET_LEVEL[asked]
    loses_chefs_table = TICKET_HAS_CHEFS_TABLE[asked] and not TICKET_HAS_CHEFS_TABLE[offered]
    return lower_level or loses_chefs_table


# --- zones and routes -------------------------------------------------------------------------

ZONES: Final[tuple[str, ...]] = ("A", "B", "C", "D")
ZONE_NAMES: Final[Mapping[str, str]] = {
    "A": "Tour/Exhibit",
    "B": "Dining",
    "C": "Chef's Table / Dining",
    "D": "Sandart",
}
# People per zone (SPEC §2): 30 since v0.8 (2026-12-09), was 25. Bookings made before keep their split.
ZONE_CAPACITY: Final = 30
# The most people one booking can take: every zone full at one start time (4 x 30 = 120).
MAX_GROUP_SIZE: Final = len(ZONES) * ZONE_CAPACITY

# The zone patterns each ticket may use (the app picks one, and the order of its visits).
# Each letter is one visit to that zone. A letter twice means two visits, together (ADD: one hour
# in D) or apart (DAD).
ZONE_PATTERNS: Final[Mapping[TicketType, tuple[str, ...]]] = {
    "TINGKAT": ("B", "C", "D"),
    "CLASSIC": ("ABD", "ACD", "ADD"),
    "CLASSIC_CT": ("ABB", "ACC", "ABC"),  # no Sandart (D)
    "PREMIUM": ("ABCD",),
    "PREMIUM_CT": ("ABCD",),  # B and C are an hour each: see LONG_VISITS
}

VISIT_MINUTES: Final = 30  # time of one visit, except the longer visits below
LONG_VISITS: Final[Mapping[TicketType, Mapping[str, int]]] = {
    "PREMIUM_CT": {"B": 60, "C": 60},
}


def visit_minutes(ticket_type: TicketType, zone: str) -> int:
    """How long one visit to `zone` lasts for a group with this ticket."""
    return LONG_VISITS.get(ticket_type, {}).get(zone, VISIT_MINUTES)


def _routes_of(patterns: tuple[str, ...]) -> tuple[str, ...]:
    """Every order of every pattern, each once: ('ADD',) -> ('ADD', 'DAD', 'DDA')."""
    routes = {"".join(order) for pattern in patterns for order in permutations(pattern)}
    return tuple(sorted(routes))


# A route is the zone letters in visiting order, one letter per visit, e.g. 'ABDC' or 'DAD'.
ROUTES: Final[Mapping[TicketType, tuple[str, ...]]] = {
    ticket_type: _routes_of(ZONE_PATTERNS[ticket_type]) for ticket_type in TICKET_TYPES
}


# --- rule sets: bookings made under earlier rules ---------------------------------------------
#
# A booking keeps the rules it was sold under until its date, time, ticket or headcount changes
# (SPEC §2 "Bookings made under earlier rules"). Rule set 1 is everything before SPEC v0.9;
# below is only what it did differently.

OLD_RULE_SET: Final = 1  # bookings made before v0.9 (2026-12-14)
RULE_SET: Final = 2  # the current rules: every new or re-checked booking

OLD_TICKET_MINUTES: Final[Mapping[TicketType, int]] = {"CLASSIC": 60}
OLD_ZONE_PATTERNS: Final[Mapping[TicketType, tuple[str, ...]]] = {
    "CLASSIC": ("AD", "AB", "AC"),
    "CLASSIC_CT": ("ACD", "ABD"),
}
OLD_ROUTES: Final[Mapping[TicketType, tuple[str, ...]]] = {
    ticket_type: _routes_of(patterns) for ticket_type, patterns in OLD_ZONE_PATTERNS.items()
}


def ticket_minutes(ticket_type: TicketType, rule_set: int = RULE_SET) -> int:
    """How long a group with this ticket stays, under its rule set."""
    if rule_set == OLD_RULE_SET and ticket_type in OLD_TICKET_MINUTES:
        return OLD_TICKET_MINUTES[ticket_type]
    return TICKET_MINUTES[ticket_type]


def zone_patterns(ticket_type: TicketType, rule_set: int = RULE_SET) -> tuple[str, ...]:
    """The zone patterns a group with this ticket may use, under its rule set."""
    if rule_set == OLD_RULE_SET and ticket_type in OLD_ZONE_PATTERNS:
        return OLD_ZONE_PATTERNS[ticket_type]
    return ZONE_PATTERNS[ticket_type]


def routes_for(ticket_type: TicketType, rule_set: int = RULE_SET) -> tuple[str, ...]:
    """Every route a group with this ticket may take, under its rule set."""
    if rule_set == OLD_RULE_SET and ticket_type in OLD_ROUTES:
        return OLD_ROUTES[ticket_type]
    return ROUTES[ticket_type]


def is_valid_route(ticket_type: TicketType, route: str, rule_set: int = RULE_SET) -> bool:
    """True if `route` makes exactly the visits of one of the ticket's patterns, in any order."""
    if ticket_type not in ROUTES:
        return False
    return route in routes_for(ticket_type, rule_set)


def zone_minutes_needed(ticket_type: TicketType, zone: str, rule_set: int = RULE_SET) -> int:
    """The least time any route of this ticket spends in `zone`; 0 if some route skips it.

    CLASSIC: A -> 30 and D -> 30 (every pattern has them), B -> 0 (ACD and ADD skip it).
    """
    least: int | None = None
    for pattern in zone_patterns(ticket_type, rule_set):
        minutes = pattern.count(zone) * visit_minutes(ticket_type, zone)
        least = minutes if least is None else min(least, minutes)
    return least or 0


# --- the day ------------------------------------------------------------------------------------

OPEN: Final = 9 * 60  # 09:00
CLOSE: Final = 21 * 60  # 21:00
GRID: Final = 30  # start times and zone slots are every 30 minutes
SLOTS_PER_DAY: Final = (CLOSE - OPEN) // GRID  # 24
LAST_START: Final = CLOSE - min(TICKET_MINUTES.values())  # 20:30
START_TIMES: Final[tuple[int, ...]] = tuple(range(OPEN, LAST_START + 1, GRID))

BOOKING_WINDOW_DAYS: Final = 183  # today up to 6 months ahead
