-- Optional synthetic seed for a disposable local MySQL instance.
-- This data is not used by the capstone Python demo or the Modules 4-6 MCP API.
CREATE DATABASE IF NOT EXISTS ai4055_capstone;
USE ai4055_capstone;

CREATE TABLE IF NOT EXISTS capstone_accounts (
    account_id BIGINT NOT NULL,
    tenant_id VARCHAR(40) NOT NULL,
    display_name VARCHAR(120) NOT NULL,
    status ENUM('active', 'paused', 'closed') NOT NULL,
    overdue_days INT NOT NULL,
    open_issue_count INT NOT NULL,
    last_activity_days INT NOT NULL,
    PRIMARY KEY (account_id),
    KEY ix_capstone_accounts_tenant_status (tenant_id, status)
);

INSERT IGNORE INTO capstone_accounts
    (account_id, tenant_id, display_name, status, overdue_days, open_issue_count, last_activity_days)
VALUES
    (1, 'north', 'Amber Studio', 'paused', 4, 0, 20),
    (2, 'south', 'Blue Harbor', 'active', 12, 2, 40),
    (3, 'north', 'Cedar Works', 'active', 0, 1, 3),
    (4, 'north', 'Juniper Labs', 'active', 15, 3, 1),
    (5, 'south', 'Maple Systems', 'paused', 2, 1, 14),
    (6, 'west', 'Paper Kite', 'closed', 0, 0, 60);
