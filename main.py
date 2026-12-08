#!/usr/bin/env python3
"""One bold crypto-and-AI prediction for 2027.

Running this script produces exactly one line of text — the entry for the
make.fun bounty "One Bold Line: Crypto and AI Predictions for 2027" — and
stores it in /output/entry.txt with no trailing newline.

Only the Python standard library is used, so the script runs anywhere a
plain Python 3 interpreter is available.
"""

import os
import sys

# The single prediction this repository exists to deliver.
FORECAST = (
    "In 2027 an AI agent will cast the deciding vote in a DAO treasury "
    "split over $1 billion \u2014 and no human will sign, veto, or even "
    "see the transaction before it settles."
)

# Where the bounty harness expects the finished line to land.
DEST_DIR = "/output"
DEST_FILE = os.path.join(DEST_DIR, "entry.txt")

# The bounty only accepts a single line of at most two hundred characters,
# so anything longer — or anything split across lines — is rejected here
# before a file is ever written.
CEILING = 200


def check_forecast(text):
    """Refuse anything that is not exactly one short, non-empty line."""
    if not text:
        raise ValueError("prediction must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("prediction must be a single line, no line breaks")
    if len(text) > CEILING:
        raise ValueError(
            "prediction is %d characters, over the %d limit"
            % (len(text), CEILING)
        )


def store(text):
    """Write the line out, then read it back to prove it survived intact."""
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(DEST_FILE, 0o644)
    with open(DEST_FILE, "r", encoding="utf-8", newline="") as handle:
        reread = handle.read()
    if reread != text:
        raise ValueError("round-trip check failed: file differs from prediction")


def run():
    """Validate the prediction, save it, and confirm where it went."""
    check_forecast(FORECAST)
    store(FORECAST)
    print("Saved a %d-character prediction to %s" % (len(FORECAST), DEST_FILE))


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError) as problem:
        print("error: %s" % problem, file=sys.stderr)
        sys.exit(1)
