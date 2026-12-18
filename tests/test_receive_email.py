import requests

from tests.support import EmailerTestCase

EMAIL_PATH = "/Emailer/email"

EMAIL = {
    "email": "eddie@eddie.com",
    "subject": "Test email subject in here",
    "body": "Simple text email body",
}


class ReceiveEmailTest(EmailerTestCase):
    deployagram_name = "ReceiveEmailTest"

    def test_accepts_an_email_request(self):
        response = self.when_the_email_is_posted(EMAIL)

        self.then_the_response_is_no_content(response)
        self.then_the_response_is_json(response)

    def when_the_email_is_posted(self, email):
        return requests.post(self.emailer_url + EMAIL_PATH, json=email, headers={"Accept": "application/json"})

    def then_the_response_is_no_content(self, response):
        self.assertEqual(204, response.status_code)

    def then_the_response_is_json(self, response):
        self.assertIn("application/json", response.headers["Content-Type"])
