# Notes

## How partners use the API

- Their systems wait ten seconds for an answer and then send the request again.
- They read the scans all day, page by page. About two million scans are added per day.

## Changes in 1.4

- `GET /shipments` returned all shipments until 1.3. Now it returns the open ones, unless `status` says something else. That makes the answers much smaller.
- No field was renamed or removed, so the number goes from 1.3 to 1.4.
