import unittest

from customer_ops.models import Ticket
from customer_ops.service import (
    filter_tickets_by_status,
    find_tickets,
    sort_tickets_by_priority,
)


class TicketServiceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tickets = [
            Ticket(3, "Replace access card", "open", 2),
            Ticket(1, "Restore account", "open", 3),
            Ticket(2, "Update contact details", "closed", 3),
            Ticket(4, "Reset password", "open", 1),
        ]

    def test_filter_tickets_by_status(self) -> None:
        self.assertEqual(
            [3, 1, 4],
            [ticket.ticket_id for ticket in filter_tickets_by_status(self.tickets, "open")],
        )

    def test_filter_returns_empty_list_when_status_has_no_matches(self) -> None:
        self.assertEqual([], filter_tickets_by_status(self.tickets, "pending"))

    def test_find_tickets_without_filters_returns_sorted_tickets(self) -> None:
        self.assertEqual(
            [1, 2, 3, 4],
            [ticket.ticket_id for ticket in find_tickets(self.tickets)],
        )

    def test_find_tickets_filters_by_status(self) -> None:
        self.assertEqual(
            [1, 3, 4],
            [ticket.ticket_id for ticket in find_tickets(self.tickets, status="open")],
        )

    def test_find_tickets_filters_by_minimum_priority(self) -> None:
        self.assertEqual(
            [1, 2, 3],
            [ticket.ticket_id for ticket in find_tickets(self.tickets, min_priority=2)],
        )

    def test_find_tickets_combines_filters(self) -> None:
        self.assertEqual(
            [1, 3],
            [
                ticket.ticket_id
                for ticket in find_tickets(self.tickets, status="open", min_priority=2)
            ],
        )

    def test_find_tickets_sorts_priority_ties_by_ticket_id(self) -> None:
        tickets = [
            Ticket(8, "Later ID", "open", 3),
            Ticket(2, "Earlier ID", "open", 3),
            Ticket(4, "Lower priority", "open", 1),
        ]

        self.assertEqual(
            [2, 8, 4],
            [ticket.ticket_id for ticket in find_tickets(tickets)],
        )

    def test_find_tickets_returns_empty_list_for_empty_or_nonmatching_input(self) -> None:
        self.assertEqual([], find_tickets([], status="open", min_priority=2))
        self.assertEqual([], find_tickets(self.tickets, status="pending"))

    def test_find_tickets_does_not_change_input_order(self) -> None:
        original_tickets = self.tickets.copy()

        result = find_tickets(self.tickets, status="open")

        self.assertEqual(original_tickets, self.tickets)
        self.assertIsNot(result, self.tickets)

    def test_sort_tickets_by_priority_then_ticket_id(self) -> None:
        self.assertEqual(
            [1, 2, 3, 4],
            [ticket.ticket_id for ticket in sort_tickets_by_priority(self.tickets)],
        )

    def test_sort_does_not_change_input_order(self) -> None:
        original_ids = [ticket.ticket_id for ticket in self.tickets]

        sort_tickets_by_priority(self.tickets)

        self.assertEqual(original_ids, [ticket.ticket_id for ticket in self.tickets])


if __name__ == "__main__":
    unittest.main()
