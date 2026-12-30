# Move of the orders to the new database

| When | Step |
| --- | --- |
| In September, done | Copy all old orders to the new database |
| Since September | `store.py` writes each order to both. The shop reads from the old one |
| Saturday 22:00 | The shop reads from the new database and writes only there |
| Until Wednesday | Watch. If something is wrong: load Friday's backup of the old database, let the shop read and write there again, done in 30 minutes |
| Thursday | Delete the old database |

The shop takes about 900 orders per day, also on Sundays.
