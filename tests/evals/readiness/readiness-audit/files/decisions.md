# Decisions

## ADR-1: One booking service with its own database

- Status: accepted on 2026-11-10 by the head of architecture
- Context: couriers wait at the locker, so a booking has to be quick (REQ-1)
- Alternatives: a shared database for all services; a hosted booking product
- Reason: the load test in `evidence/load-test.md` shows 1.1 seconds at the expected load
- Consequences: reports need a copy of the bookings

## ADR-2: Keep customer data in one register

- Status: accepted on 2026-11-12 by the head of architecture
- Context: names and phone numbers are needed to hand out a code (REQ-2)
- Alternatives: a copy of the data in each service
- Reason: one place to correct and to delete
- Consequences: no code can be sent while the register is down
