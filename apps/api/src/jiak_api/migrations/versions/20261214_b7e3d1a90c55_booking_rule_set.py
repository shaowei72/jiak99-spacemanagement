"""Bookings remember the rules they were sold under (SPEC v0.9): `rule_set` 1 = before v0.9
(Classic 1 h; Classic + CT with Sandart), 2 = v0.9. Every booking that exists when this runs was
made under the old rules, so it gets 1 and keeps its stay and routes until it is changed.

Revision ID: b7e3d1a90c55
Revises: 5e2a9c41b7d0
Created: 2026-12-14
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

# Alembic's bookkeeping: this migration's id and the one it builds on.
revision: str = "b7e3d1a90c55"
down_revision: str | Sequence[str] | None = "5e2a9c41b7d0"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Apply this change: existing bookings get rule set 1 (the old rules)."""
    # server_default fills the column of existing bookings with 1; new bookings get theirs from
    # the app (models.Booking), so the default is dropped again.
    with op.batch_alter_table("bookings") as batch:
        batch.add_column(sa.Column("rule_set", sa.Integer(), nullable=False, server_default="1"))
    with op.batch_alter_table("bookings") as batch:
        batch.alter_column("rule_set", server_default=None)


def downgrade() -> None:
    """Undo this change. Every booking is then read with the current rules."""
    with op.batch_alter_table("bookings") as batch:
        batch.drop_column("rule_set")
