"""The Dog Reviews the Mailman.

Writes one funny one-line review a dog gives the mailman, under
200 characters. Pure stdlib, no network, no secrets.

Why this line: it is written in the dog's own voice and priorities
-- smell first, mail second, grudges always. The dog reviews the
mailman the way a customer reviews a bad tradesman: one star, a
list of complaints, and an escalation. The twist is that the
mailman never brings the dog anything at all, so the dog's
grievance is a labour dispute over a job the dog never asked for,
and the final complaint goes to the only authority a dog knows:
the fence. A grudge, a suspicion and a small triumph in one line.
The review is tight and complete: rating, evidence, verdict, and
the punchline is the escalation itself -- a dog filing a formal
complaint with a fence.
"""

import os
import sys

LINE = (
    "One star. He visits daily, smells of every dog in town, "
    "and never once brings me the mail. "
    "I have reported him to the fence."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR may be a directory or a file path.
    if out_dir.endswith(".txt"):
        path = out_dir
        directory = os.path.dirname(path) or "."
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)

    # Self-check gate: 1-200 chars, single line, not whitespace-only.
    if not (1 <= len(LINE) <= 200):
        sys.exit("gate failed: length %d not in 1..200" % len(LINE))
    if LINE.strip() == "":
        sys.exit("gate failed: line is whitespace-only")
    if "\n" in LINE or "\r" in LINE:
        sys.exit("gate failed: line is not a single line")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

    # Byte-exact read-back verification.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != LINE:
        sys.exit("verification failed: read-back differs from LINE")
    print("wrote %d chars to %s" % (len(LINE), path))


if __name__ == "__main__":
    main()
