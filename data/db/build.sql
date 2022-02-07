CREATE TABLE IF NOT EXISTS exp(
    UserID interger PRIMARY KEY,
    XP interger DEFAULT 0,
    level interger DEFAULT 0,
    XPLock text DEFAULT CURRENT_TIMESTAMP
);