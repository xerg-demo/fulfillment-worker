import io
import os

import boto3
from reportlab.pdfgen import canvas

s3 = boto3.client("s3", region_name=os.environ["AWS_REGION"])
BUCKET = os.environ["RECEIPTS_BUCKET"]


def store_receipt(order: dict, customer: dict) -> str:
    buf = io.BytesIO()
    pdf = canvas.Canvas(buf)
    pdf.drawString(72, 720, f"Larkfield Coffee receipt for order {order['id']}")
    pdf.drawString(72, 700, f"Customer: {customer['email']}")
    pdf.save()
    key = f"receipts/{order['id']}.pdf"
    s3.put_object(Bucket=BUCKET, Key=key, Body=buf.getvalue(), ContentType="application/pdf")
    return s3.generate_presigned_url("get_object", Params={"Bucket": BUCKET, "Key": key}, ExpiresIn=604800)
