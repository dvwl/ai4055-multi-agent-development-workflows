# AI4055 Capstone Python starter

Small, synthetic, standard-library-only customer-operations code for Module 9. It provides a multi-file baseline learners can inspect and extend. It does not connect to production data or implement a real authentication system.

## Run baseline tests

From this directory:

```console
python -m unittest discover -s tests -v
```

Run the small synthetic demonstration:

```console
python demo.py
```

## Capstone materials

- `feature-request.md` — dashboard request with explicit unanswered policy questions.
- `sample_accounts.csv` — six synthetic accounts across three tenants; the Python demo loads this as its local fixture.
- `seed_mysql.sql` — optional matching seed for a disposable local MySQL database.
- `customer_health/` — a small domain, repository, and service boundary.
- `tests/` — passing baseline behavior tests. Add tests for any new behavior.

The CSV is the default and requires no database. To inspect the same sample in MySQL Workbench, connect to a **disposable local MySQL Server** and run `seed_mysql.sql`; it creates the separate `ai4055_capstone` database and inserts the matching rows. Verify with `SELECT * FROM ai4055_capstone.capstone_accounts ORDER BY account_id;`. The capstone app still loads the CSV, does not connect to MySQL, and the Modules 4–6 MCP API does not expose these rows. Both files are synthetic teaching data; do not use production records.

Open the course repository root in VS Code to use workspace instructions, agents, prompts, and skills. Use only synthetic data. Resolve open policy questions with the facilitator before implementing them.

The Modules 4–6 MCP tool currently returns schema metadata only; it does not retrieve these account records or operational telemetry. The capstone uses this in-memory fixture for local behavior. Do not claim the MCP tool supplied customer data, and do not add a telemetry query until its data scope and authorization policy are approved.
