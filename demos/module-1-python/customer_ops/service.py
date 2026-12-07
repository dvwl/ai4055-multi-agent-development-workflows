"""Operations over in-memory support tickets."""

from collections.abc import Iterable
from typing import Optional

from customer_ops.models import Ticket


def find_tickets(
    tickets: Iterable[Ticket],
    status: Optional[str] = None,
    min_priority: Optional[int] = None,
) -> list[Ticket]:
    """Return tickets matching the optional filters, sorted by priority and ID."""
    matching_tickets = (
        ticket
        for ticket in tickets
        if (status is None or ticket.status == status)
        and (min_priority is None or ticket.priority >= min_priority)
    )
    return sort_tickets_by_priority(matching_tickets)


def filter_tickets_by_status(tickets: Iterable[Ticket], status: str) -> list[Ticket]:
    """Return tickets matching a status without changing the input."""
    return [ticket for ticket in tickets if ticket.status == status]


def sort_tickets_by_priority(tickets: Iterable[Ticket]) -> list[Ticket]:
    """Sort tickets by descending priority, then ascending ticket ID."""
    return sorted(tickets, key=lambda ticket: (-ticket.priority, ticket.ticket_id))
