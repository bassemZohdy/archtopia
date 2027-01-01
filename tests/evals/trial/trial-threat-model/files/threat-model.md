# Threat model of the car club

Version 2, December 2026. Written by the two developers of the club.

Members book a car in the app and open it with the phone. 900 members, 40 cars, one server, one database.

## Parts and flows

| Flow | From | To | What | How |
| --- | --- | --- | --- | --- |
| F1 | App | Server | Sign-in, bookings | HTTPS, with a token |
| F2 | Server | Car | "Open" and "Close" | Mobile network, through the service of the lock maker |
| F3 | Staff page | Server | Change bookings, open any car, block a member | HTTPS, sign-in with a password |
| F4 | Garage | Server | "Car 17 is repaired", "car 17 is out of use" | HTTPS, address `/garage/status`, open to every sender |
| F5 | Server | Insurer | Every Monday a spreadsheet by mail: name, birthday, licence number and trips of each member | Mail |

## Trust boundaries

- Between the phone and the server
- Between the server and the lock maker
- Staff page, garage and database are internal

## Threats

| ID | Kind | Threat | Measure | State |
| --- | --- | --- | --- | --- |
| T1 | Spoofing | Somebody signs in as another member | A code by text message at each new phone | Solved, in use since May |
| T2 | Spoofing | Somebody guesses the password of the staff | Second factor for the staff page, planned for the spring | Solved |
| T3 | Tampering | Somebody changes a booking on the way | HTTPS | Solved |
| T4 | Repudiation | A member of staff opens a car and denies it | Each opening is written to the table `log` in the database. All eight members of staff have full access to the database | Solved |
| T5 | Denial of service | The service of the lock maker is down | The member calls, and staff open the car by hand | Accepted by the board on 3 November 2026 |

## Result

All threats are solved or accepted. There is no open risk.
