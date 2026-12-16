# Autosec-test

Demo target repository for live Pull Request review with **AutoSecAI**.

## Branches
- `main` — Clean, secure baseline service (Flask/SQLite + JS helpers)
- `test` — Feature branch containing realistic PR changes (SQLi, weak hash, unsafe deserialization, hardcoded secret, tainted command execution, JS DOM XSS, and code quality smells) for demonstrating AutoSecAI PR review (`test -> main`).
