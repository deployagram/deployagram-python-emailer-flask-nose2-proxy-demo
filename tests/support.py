import threading
import unittest
from wsgiref.simple_server import WSGIRequestHandler, make_server

from emailer.app import create_app

APP_PORT = 8080


class QuietHandler(WSGIRequestHandler):
    def log_message(self, *args):
        pass


class EmailerTestCase(unittest.TestCase):
    """Given the Emailer is running: serves it on a fixed port. The tests call it directly."""

    @classmethod
    def setUpClass(cls):
        cls.server = make_server("127.0.0.1", APP_PORT, create_app(), handler_class=QuietHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    @property
    def emailer_url(self):
        return f"http://127.0.0.1:{APP_PORT}"
