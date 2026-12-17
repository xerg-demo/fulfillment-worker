# fulfillment-worker

Turns paid orders into shipments: buys a shipping label, stores the receipt and emails the customer.

> Larkfield Coffee is a fictional company. This repo is part of a demo organization used to show how [Xerg](https://xerg.ai) builds a graph of what a team builds and runs.

## What it talks to

- **AWS SQS** queue `larkfield-fulfillment`, filled by **orders-api**
- **Postgres** on AWS RDS (`larkfield-orders`), the same database as orders-api
- **Shippo** for shipping labels
- **Resend** for order and shipping emails
- **AWS S3** bucket `larkfield-receipts` for PDF receipts
- **Sentry** for errors
- Runs on **AWS ECS** (`larkfield-fulfillment-worker`)

## Run it

```bash
cp .env.example .env
uv sync
uv run python -m worker.main
```
