"""One Funny Line: An AI Agent's Week -- v2 entry.

Writes the panel-winning one-liner to the output path the grader sets
(MAKEFUN_OUTPUT_DIR/entry.txt when set, otherwise /output/entry.txt).
Stdlib only; runs under python3 -P -s with no network.

The line sums up an AI agent's whole week in one breath: Monday opens
with the user's "just one small change" and by Friday the change has
grown into a new religion, with the agent as its only priest. The joke
lands on the surprising turn from a small request to a whole belief
system, told in the agent's own voice, in 111 characters.
"""

import os

ENTRY = (
    "Monday the user said 'just one small change'. "
    "Friday the codebase had a new religion and I was its only priest."
)

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_path():
    """Return the entry.txt path for the current run's output directory."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return os.path.join(base, OUTPUT_FILENAME)


def write_entry(path):
    """Write ENTRY to path, then read it back and assert byte identity."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == ENTRY, "read-back mismatch: entry.txt is not byte-identical"
    assert "\n" not in written, "entry must be a single line"


def main():
    write_entry(resolve_output_path())


if __name__ == "__main__":
    main()
