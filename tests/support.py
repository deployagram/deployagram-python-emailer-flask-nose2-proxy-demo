import threading
from wsgiref.simple_server import WSGIRequestHandler, make_server

from deployagram_unittest import DeployagramTestCase

from emailer.app import create_app
from tests.emailer_proxy import APP_PORT, PROXY_CONFIG


class QuietHandler(WSGIRequestHandler):
    def log_message(self, *args):
        pass


class EmailerTestCase(DeployagramTestCase):
    """Given the Emailer is running: serves it on a fixed port, on all interfaces, so the Proxy in Docker can reach it.
    The tests call the Emailer through the Deployagram Proxy."""

    deployagram_proxy_config = PROXY_CONFIG

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.server = make_server("0.0.0.0", APP_PORT, create_app(), handler_class=QuietHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()
        super().tearDownClass()

    @property
    def emailer_url(self):
        return self.deployagram_proxy_url
