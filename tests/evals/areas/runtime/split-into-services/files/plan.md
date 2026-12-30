# Plan: from one application to services

**Why:** The code is hard to understand. Everything calls everything.

**Who:** The five developers who look after the shop today.

**Services:** Catalog, Prices, Stock, Customers, Orders and Shipping, each in its own repository.

**Data:** All six use the present database schema `shop`, so we do not have to move any data. Orders also writes the column `stock.reserved`, as it does today.

**Calls:** To place an order, Orders calls Customers, Catalog, Prices, Stock and Shipping by HTTP, one after the other.

**Releases:** As today, all together, every second Thursday.

**Load:** 20 orders per minute. The present server is about a tenth busy.
