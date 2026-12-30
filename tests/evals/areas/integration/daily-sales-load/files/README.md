# Sales load

Runs each night at 02:00 and copies the sales of the day before from the shop database to the warehouse. The reports read the table `sales_facts`.

Shops send each sale at once. Our market stalls have no network. They hand in their sales when they are back, up to three days later.
