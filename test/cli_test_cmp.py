"""Comparison for the documented examples which report an error.

`usbman` prints its errors through logging, which prefixes every line with a
timestamp the documentation leaves out, and a transcript block cannot express
a trailing newline. This comparison ignores both.
"""

import re

TIMESTAMP = re.compile(rb'^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d{3} ', re.MULTILINE)


def compare(expected: bytes, actual: bytes) -> bool:
    return TIMESTAMP.sub(b'', expected).rstrip(b'\n') == TIMESTAMP.sub(b'', actual).rstrip(b'\n')
