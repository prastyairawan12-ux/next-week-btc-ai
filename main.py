"""next-week-btc-ai: write the one-line Bitcoin + AI agents prediction to /output/entry.txt.

The entry text is fixed and must not change: the checks below verify the
written file byte-for-byte against the expected content and its SHA-256
digest, so any accidental edit to ENTRY_TEXT fails loudly instead of
silently producing a wrong submission.
"""

import hashlib
import os

ENTRY_TEXT = "Next week Bitcoin tests $40,000, bounces on dip-buying, and AI agents declare the bottom six times before lunch on Monday."

# SHA-256 of ENTRY_TEXT encoded as UTF-8 with no trailing newline.
EXPECTED_SHA256 = "aa94adaa134e397bad2cca8e02ffdb24bab9e319ed754c2802126cc655fc510c"

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def _expected_bytes() -> bytes:
    return ENTRY_TEXT.encode("utf-8")


def main() -> None:
    # Gate validation on the exact text: reject empty/whitespace-only text,
    # reject leading or trailing whitespace (which would change the byte
    # output), enforce the 1-280 character gate, and require exactly one
    # sentence (a single terminating period).
    if not ENTRY_TEXT or not ENTRY_TEXT.strip():
        raise SystemExit("Entry text must not be empty or only whitespace.")
    if ENTRY_TEXT != ENTRY_TEXT.strip():
        raise SystemExit("Entry text must not have leading or trailing whitespace.")
    if not (MIN_CHARS <= len(ENTRY_TEXT) <= MAX_CHARS):
        raise SystemExit(
            f"Entry text length {len(ENTRY_TEXT)} is outside the gate "
            f"{MIN_CHARS}-{MAX_CHARS} characters."
        )
    if ENTRY_TEXT.count(".") != 1 or not ENTRY_TEXT.endswith("."):
        raise SystemExit("Entry text must be exactly one sentence.")

    expected = _expected_bytes()
    if hashlib.sha256(expected).hexdigest() != EXPECTED_SHA256:
        raise SystemExit(
            "Internal check failed: ENTRY_TEXT does not match EXPECTED_SHA256. "
            "The entry text must not be edited."
        )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exact bytes, no trailing newline, no encoding surprises.
    with open(OUTPUT_PATH, "wb") as f:
        f.write(expected)

    # Verify after write: exact bytes and SHA-256 digest.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != expected:
        raise SystemExit(
            "Verification failed: /output/entry.txt does not match the entry "
            "text byte-for-byte."
        )
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"Verification failed: /output/entry.txt sha256 {digest} does not "
            f"match expected {EXPECTED_SHA256}."
        )
    print(f"Wrote {len(ENTRY_TEXT)} characters to {OUTPUT_PATH} (sha256 {digest})")


if __name__ == "__main__":
    main()
