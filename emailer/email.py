import json
from dataclasses import dataclass


class MalformedEmailError(Exception):
    """Raised when a request body cannot be read as an email."""


@dataclass(frozen=True)
class Email:
    email: str | None
    subject: str | None
    body: str | None


def parse_email(raw_body: str) -> Email:
    try:
        fields = json.loads(raw_body)
    except json.JSONDecodeError as error:
        raise MalformedEmailError(str(error)) from error
    if not isinstance(fields, dict):
        raise MalformedEmailError("the body is not a JSON object")
    return Email(email=fields.get("email"), subject=fields.get("subject"), body=fields.get("body"))
