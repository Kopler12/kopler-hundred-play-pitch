import os
import sys

# A tiny paper boat, folded once and sent out to see how far the tide takes it.

PITCH = (
    "Name: Paper Tide\n"
    "Hook: You fold a living paper sea into new shapes every run, and the sea remembers every fold you ever made.\n"
    "Core loop: In the first 30 seconds you crease a tide-paper island, launch a paper boat, and watch currents carry it toward the one lighthouse that moved since your last run.\n"
    "Why replay: Every fold reshapes currents, storms shuffle the lighthouse, and your boat's wake etches a permanent route-map, so no two seas — and no two voyages — ever repeat."
)


def self_check(text):
    lines = text.split("\n")
    if len(lines) != 4:
        raise ValueError(f"expected exactly 4 lines, got {len(lines)}")
    if not text.strip():
        raise ValueError("pitch must not be empty")
    words = len(text.split())
    if words > 120:
        raise ValueError(f"pitch too long: {words} words > 120")
    chars = len(text)
    if chars > 800:
        raise ValueError(f"pitch too long: {chars} characters > 800")
    return words, chars


def main():
    words, chars = self_check(PITCH)
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"wrote {out_path}: 4 lines, {words} words, {chars} characters")


if __name__ == "__main__":
    sys.exit(main())
