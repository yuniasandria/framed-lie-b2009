"""Alarm clock on strike, one sentence."""
import os
from pathlib import Path

LINE = "I struck at 11:47 p.m. after hearing you rehearse, \"Sorry, Dana, my alarm never went off,\" because I refuse to be framed for a lie you had already scheduled."

def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    path = Path(out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n")

if __name__ == "__main__":
    main()
