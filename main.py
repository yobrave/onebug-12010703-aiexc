import json
import os
import pathlib

BOUNTY = "u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106"
LIMIT = 240
STAMP = "aiexc-2026-12-01-carrier"


class Carrier:
    def __init__(self, root):
        self.root = root
        self.source = root / "entry.txt"

    def load(self):
        blob = self.source.read_bytes()
        line = blob.decode("utf-8").strip()
        if not line:
            raise SystemExit("entry.txt holds no usable text")
        return line

    def place(self, text):
        room = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        room.mkdir(parents=True, exist_ok=True)
        slot = room / "entry.txt"
        slot.write_bytes(text.encode("utf-8") + b"\n")
        return slot


def main():
    me = pathlib.Path(__file__).resolve().parent
    bot = Carrier(me)
    line = bot.load()
    if len(line) > LIMIT:
        raise SystemExit("entry exceeds the bounty limit")
    slot = bot.place(line)
    echo = slot.read_text(encoding="utf-8").strip()
    report = {
        "bounty": BOUNTY,
        "stamp": STAMP,
        "chars": len(echo),
        "same": echo == line,
        "slot": str(slot),
    }
    print(json.dumps(report))


if __name__ == "__main__":
    main()
