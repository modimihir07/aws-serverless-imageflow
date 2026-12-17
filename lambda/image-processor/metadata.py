import os
from datetime import datetime, timezone
import boto3

TABLE_NAME = os.environ["METADATA_TABLE"]
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)


def put_image_metadata(
    image_id: str,
    original_key: str,
    variants: list[str],
    file_size: int,
    content_type: str,
    blurhash: str | None = None,
    upload_date: str | None = None,
) -> dict:
    ts = upload_date or datetime.now(timezone.utc).isoformat()
    item = {
        "image_id": image_id,
        "upload_date": ts,
        "original_key": original_key,
        "variants": variants,
        "file_size": file_size,
        "content_type": content_type,
        "status": "completed",
        "blurhash": blurhash or "",
        "ttl": int(datetime.now(timezone.utc).timestamp()) + 86400 * 365,
    }
    # DynamoDB base table uses image_id as the sole hash_key so attribute_not_exists(image_id)
    # atomically prevents duplicate writes across S3 retries regardless of timestamp.
    table.put_item(
        Item=item,
        ConditionExpression="attribute_not_exists(image_id)",
    )
    return item


def update_status(image_id: str, status: str, error: str | None = None) -> None:
    expr = "SET #s = :s"
    attrs = {":s": status}
    names = {"#s": "status"}
    if error:
        expr += ", error_message = :e"
        attrs[":e"] = error
    table.update_item(
        Key={"image_id": image_id},
        UpdateExpression=expr,
        ExpressionAttributeValues=attrs,
        ExpressionAttributeNames=names,
    )
