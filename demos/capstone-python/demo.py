"""Print a tenant-scoped page from the synthetic capstone data."""

from pathlib import Path

from customer_health.repository import load_accounts_csv
from customer_health.service import list_accounts


def main() -> None:
    repository = load_accounts_csv(Path(__file__).with_name("sample_accounts.csv"))
    for account in list_accounts(repository, "north"):
        print(
            f"{account.account_id}: {account.display_name} "
            f"(status={account.status}, overdue_days={account.overdue_days})"
        )


if __name__ == "__main__":
    main()
