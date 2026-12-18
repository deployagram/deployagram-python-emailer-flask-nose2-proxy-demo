from flask import Flask, Response, request

from emailer.email import Email, MalformedEmailError, parse_email

EMAIL_PATH = "/Emailer/email"


def create_app() -> Flask:
    app = Flask(__name__)
    app.add_url_rule(EMAIL_PATH, endpoint="email", view_func=receive_email, methods=["POST"])
    return app


def receive_email() -> Response:
    try:
        email = parse_email(request.get_data(as_text=True))
    except MalformedEmailError:
        return Response(status=400, content_type="application/json")
    log_receipt(email)
    return Response(status=204, content_type="application/json")


def log_receipt(email: Email) -> None:
    print(f'Received email for {email.email} with subject "{email.subject}": {email.body}')
