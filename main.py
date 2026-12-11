#!/usr/bin/env python3
"""Write the entry text for the make.fun bounty
u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.

The gate requires UTF-8 text of 1 to 180 characters; the judge brief
requires one sentence of at most 25 words with a realistic error code.
"""
import os
import stat
from pathlib import Path

TEXT = 'ERR_NAME_CACHE_MISS: Subject "Dave" expired after 3 seconds; please retry introduction.'


def main() -> None:
    assert 1 <= len(TEXT) <= 180, f"entry must be 1-180 characters, got {len(TEXT)}"
    assert len(TEXT.split()) <= 25, f"entry must be at most 25 words, got {len(TEXT.split())}"
    assert TEXT.strip(), "entry must not be only whitespace"
    assert TEXT.endswith(".") and TEXT.count(".") == 1, "entry must be a single sentence"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(TEXT, encoding="utf-8")
    os.chmod(out_path, 0o644)

    written = out_path.read_text(encoding="utf-8")
    assert written == TEXT, "re-read entry does not match the intended text"
    assert stat.S_IMODE(out_path.stat().st_mode) == 0o644, "entry.txt must be mode 0644"
    print(f"wrote {out_path} ({len(written)} chars, {len(written.split())} words)")


if __name__ == "__main__":
    main()
