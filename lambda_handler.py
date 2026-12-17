import os
from io import BytesIO
import urllib.parse
import boto3
from PIL import Image

s3_instance = boto3.client("s3")
OUTPUT_BUCKET = os.environ["OUTPUT_BUCKET"]

def lambda_handler(evt, ctx):
    for record in evt["Records"]:
        src_bucket = record["s3"]["bucket"]["name"]
        src_key = urllib.parse.unquote_plus(record["s3"]["object"]["key"])

        # Download image from input bucket into memory
        res = s3_instance.get_object(Bucket=src_bucket, Key=src_key)
        img_bytes = res["Body"].read()

        # Process image: convert to grayscale and resize to max 800x800
        with Image.open(BytesIO(img_bytes)) as img:
            processed = img.convert("L")  # "L" = grayscale
            processed.thumbnail((800, 800))

            buffer = BytesIO()
            processed.save(buffer, format="JPEG", quality=85)
            buffer.seek(0)

        # Upload processed image to output bucket
        base_name = os.path.splitext(os.path.basename(src_key))[0]
        out_key = f"processed/{base_name}_bw.jpg"

        s3_instance.put_object(
            Bucket=OUTPUT_BUCKET,
            Key=out_key,
            Body=buffer,
            ContentType="image/jpeg",
        )
        print(f"Processed {src_bucket}/{src_key} -> {OUTPUT_BUCKET}/{out_key}")

    return {"statusCode": 200, "body": "Success"}