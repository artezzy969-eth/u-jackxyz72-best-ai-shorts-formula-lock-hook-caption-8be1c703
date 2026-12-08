"""Best AI Shorts Formula -- Lock Hook, Caption & Retention.

Writes the paste-ready, rerunnable AI Shorts formula to entry.txt
in the output directory. Stdlib only. Deterministic: the same bytes
on every run, no trailing newline, 1-280 chars.
"""

import os
import tempfile

ENTRY = (
    "HOOK 0-2s: 06:00 alarm, 'WALLET MOVED', voice 'It farmed while I slept.' "
    "CAPTIONS word-by-word bold yellow low, white #s BEATS 0-6 alarm+bal 6-18 agent 02:00/03:30/05:00 1 line ea; "
    "18-24 1 fail 24-30 bal now+'Tomorrow: did it sell?' "
    "TOOLS CapCut .15s 1.2x. SERIES same hook+next Q"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace"
    assert all(ord(c) < 128 for c in ENTRY), "ASCII only"
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, target)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
