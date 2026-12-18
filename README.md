# Deployagram Python Emailer Demo (Flask, nose2, Proxy)

A Flask service that accepts an email request and responds, with its tests run by nose2. The Emailer is an HTTP server only: it does
not use Kafka. Its tests call it through the Deployagram HTTP Proxy, once the tests are instrumented.

## What it does

* `POST /Emailer/email` accepts a JSON email: `{ email, subject, body }`. It responds `204 No Content`, with `Content-Type: application/json`.
* A body that is not valid JSON, or not a JSON object, is rejected with `400`.
* Any other method on that path is rejected with `405`.

## Tech

* Python 3.13, Flask
* nose2 for the tests. nose2 runs `unittest.TestCase` classes, so the tests are unittest tests

## Project layout

```
emailer/
    app.py      the Flask app, with POST /Emailer/email
    email.py    parses the email request body
tests/
    support.py                    serves the Emailer on a fixed port for the tests
    test_receive_email.py         a valid email is accepted
    test_reject_invalid_email_request.py   a malformed email is rejected, and a GET is refused
nose2.cfg                         nose2 looks for the tests in tests/
```

## Run the application

```bash
.venv/bin/flask --app emailer.app:create_app run --port 8080
```

## Run the tests

```bash
python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m nose2
```

## Deployagram

The tests are instrumented with Deployagram. Each test calls the Emailer through the Deployagram HTTP Proxy, which forwards the call to the
Emailer and records the request and the response in the Collector.

* `tests/__init__.py` starts the Collector and the Proxy for the run, through `deployagram-unittest`.
* `tests/emailer_proxy.py` names the Emailer for the Proxy: the caller is `EmailClient`, and the proxied app is `Emailer`. The Emailer is on
  port 8080, which the Proxy reaches as `host.docker.internal`.
* `tests/support.py` serves the Emailer on all interfaces, so the Proxy in Docker can reach it. Each test's end is marked as
  `<class name>.<test method>` by `deployagram-unittest`.
* `.github/workflows/prod-release.yml` starts a Collector before the build, marks the test run complete, runs the contract query, flushes the
  run to Deployagram Cloud, and runs the contract check.

To run the tests with Deployagram, copy the `.env` and `.deployagram` files into this folder. Neither is checked in.

The `deployagram-*` packages (`deployagram-environment`, `deployagram-unittest`, `deployagram-core`, `deployagram-logger-client`) are pinned in `requirements.txt`, so `pip install -r requirements.txt` installs them from PyPI.

## License Files

You will need to obtain a license to be able to use Deployagram. This can be done through the deployagram.com site.
