"""Reads order events from SQS (sent by orders-api) and fulfills them."""
import json
import os

import boto3
import sentry_sdk

from worker import db, emails, receipts, shipping

sentry_sdk.init(dsn=os.environ.get("SENTRY_DSN"), traces_sample_rate=0.1)

sqs = boto3.client("sqs", region_name=os.environ["AWS_REGION"])
QUEUE_URL = os.environ["FULFILLMENT_QUEUE_URL"]


def handle(event: dict) -> None:
    order = db.get_order(event["orderId"])
    customer = db.get_customer(order["customer_id"])
    label = shipping.buy_label(customer["address"])
    receipt_url = receipts.store_receipt(order, customer)
    db.mark_shipped(order["id"], label["tracking_number"])
    emails.send_shipped(customer["email"], label["tracking_url"], receipt_url)


def run() -> None:
    while True:
        resp = sqs.receive_message(QueueUrl=QUEUE_URL, MaxNumberOfMessages=10, WaitTimeSeconds=20)
        for msg in resp.get("Messages", []):
            handle(json.loads(msg["Body"]))
            sqs.delete_message(QueueUrl=QUEUE_URL, ReceiptHandle=msg["ReceiptHandle"])


if __name__ == "__main__":
    run()
