import requests

from tests.support import EmailerTestCase

EMAIL_PATH = "/Emailer/email"

MALFORMED_JSON = '{"email": "eddie@eddie.com"'


class RejectInvalidEmailRequestTest(EmailerTestCase):
    deployagram_name = "RejectInvalidEmailRequestTest"

    def test_rejects_an_email_that_is_not_valid_json(self):
        response = self.when_malformed_json_is_posted()

        self.then_the_response_is_bad_request(response)

    def test_rejects_an_email_request_that_is_not_a_post(self):
        response = self.when_the_email_path_is_requested_with_get()

        self.then_the_response_is_method_not_allowed(response)

    def when_malformed_json_is_posted(self):
        return requests.post(
            self.emailer_url + EMAIL_PATH,
            data=MALFORMED_JSON,
            headers={"Content-Type": "application/json"},
        )

    def when_the_email_path_is_requested_with_get(self):
        return requests.get(self.emailer_url + EMAIL_PATH)

    def then_the_response_is_bad_request(self, response):
        self.assertEqual(400, response.status_code)

    def then_the_response_is_method_not_allowed(self, response):
        self.assertEqual(405, response.status_code)
