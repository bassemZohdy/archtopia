# Our two regions

| Part | North | South |
| --- | --- | --- |
| Front door | 2 | 1 |
| Web shop | 6 servers | 3 servers, the same size |
| Orders | 4 | 4 |
| Database | writes | reads the order log of the north |
| Sign-in | 2 | none |
| Dashboards and alarms | yes | none |

- In normal times all shoppers go to the north.
- The traffic switch asks the front door of the north every 30 seconds. After three missed answers it changes the address of the shop to the south.
- The address is given out with a lifetime of 3,600 seconds.
- Then the database in the south takes over the writing. A script does this.
- When the north is back, we "switch it round again".
- We have not tried any of this with real shoppers. In 2024 a colleague tried the script with a test database.

In the last three years the north was gone twice, for about four hours each time.
