PRAGMA foreign_keys=ON;
CREATE TABLE accounts (uid TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL);
CREATE TABLE memberships (uid TEXT PRIMARY KEY NOT NULL, account_uid TEXT NOT NULL REFERENCES accounts(uid));
INSERT INTO accounts VALUES ('523b03fb-37fe-48fa-aa28-d684f43b966f', 'Original');
INSERT INTO memberships VALUES ('63a4f529-cf14-4863-a67f-d4ff8674c542','523b03fb-37fe-48fa-aa28-d684f43b966f');
