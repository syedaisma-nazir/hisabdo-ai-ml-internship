# Day 16 – Testing

## Successful Request

A valid transaction list was submitted to:

POST /insights

Expected result:

- HTTP 200
- Total spending
- Highest spending category
- Category percentage
- Financial insight

## Invalid Request

An invalid request was also tested.

Example:

```json
{
  "transactions": []
}