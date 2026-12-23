# Payments API

A small payments service built with Python and FastAPI. I work on core banking
payments, and I'm building this to practise designing an API from scratch.

## What it can do

| Request | What it does | Responses |
|---|---|---|
| `GET /health` | Confirms the service is running | `200` |
| `POST /payments` | Creates a payment with status `PENDING` | `201`, or `422` if the data is invalid, such as a negative amount |
| `GET /payments/{payment_id}` | Returns one payment | `200`, or `404` if it doesn't exist |

Example request body for `POST /payments`:

```json
{
  "debit_account": "1001",
  "credit_account": "1002",
  "amount": 500
}
```

## How to run it

You need [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run fastapi dev src/payments_api/main.py
```

Then open http://127.0.0.1:8000/docs to try it in the browser.

## Status

In progress. Payments are stored in a SQLite database, created automatically on first run.

Next steps:

- [x] Store payments in a database
- [ ] Move from SQLite to PostgreSQL
- [ ] Add automated tests
- [ ] Use `Decimal` instead of `float` for amounts
