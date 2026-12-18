from pathlib import Path

from deployagram_unittest import shared_environment

# One stack for the run: the Collector, and the Proxy in front of the Emailer.
shared_environment(Path(__file__).resolve().parent.parent)
