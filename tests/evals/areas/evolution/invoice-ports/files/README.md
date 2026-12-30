# Invoices

Hexagonal architecture: `domain/` holds the rules and knows no technology. It talks to the outside through the ports in `domain/ports.py`. The adapters are in `adapters/`. So we can exchange the database or the mail server without touching the rules.
