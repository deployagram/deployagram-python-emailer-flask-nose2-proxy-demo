"""Shared Deployagram settings for the Emailer tests.

The Proxy runs in Docker, so it reaches the Emailer on the host through host.docker.internal, on a fixed port.
"""

APP_PORT = 8080
APP_URL_FOR_PROXY = f"http://host.docker.internal:{APP_PORT}"

PROXY_CONFIG = {
    "proxy.namesOfSourceApps.Emailer/email": "EmailClient",
    "proxy.proxiedAppNames.Emailer/email": "Emailer",
    "proxy.proxiedApps.Emailer/email": APP_URL_FOR_PROXY + "/Emailer/email",
}
