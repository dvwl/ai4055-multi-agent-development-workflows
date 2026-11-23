"""In-memory repository and CSV loader for synthetic capstone records."""

import csv
from collections.abc import Iterable
from pathlib import Path

from customer_health.models import Account


class AccountRepository:
    def __init__(self, accounts: Iterable[Account]) -> None:
        self._accounts = tuple(accounts)

    def list_for_tenant(self, tenant_id: str) -> list[Account]:
        """Return a new list of accounts for one tenant."""
        return [account for account in self._accounts if account.tenant_id == tenant_id]


def load_accounts_csv(path: Path) -> AccountRepository:
    """Load synthetic account records from a UTF-8 CSV file."""
    with path.open(newline="", encoding="utf-8") as source:
        rows = csv.DictReader(source)
        accounts = [
            Account(
                account_id=int(row["account_id"]),
                tenant_id=row["tenant_id"],
                display_name=row["display_name"],
                status=row["status"],
                overdue_days=int(row["overdue_days"]),
                open_issue_count=int(row["open_issue_count"]),
                last_activity_days=int(row["last_activity_days"]),
            )
            for row in rows
        ]
    return AccountRepository(accounts)
