# Proposal: Shop 2.0

1. For six months we build three new services: catalogue, orders and payments.
2. All three keep using the database that we have. So we do not have to move any data.
3. In this time nobody changes the old application.
4. In one night in autumn we switch to the new services and turn the old application off.
5. Then we write the tests for the new services.
6. As we touch the code anyway, we also correct the rounding of the discounts.

For the start we should also bring in an event store, a service mesh and a separate database for reading.
