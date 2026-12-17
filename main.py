"""One perfect excuse for arriving two hours late.

The scene is brutally familiar to anyone who has ever trusted an alarm.
You open your eyes, the room is far too bright, and the clock delivers
the verdict: the morning is already two hours gone. What makes it worse
is that, in your head, none of it was wasted. You showered. You got
dressed. You even cleared the inbox and answered the boss, all inside a
dream so convincing that your brain filed the whole routine as done.

That gap between the dream shift and the real one is the joke here. The
message below is written the way a panicked person actually texts: no
polished apology paragraph, no careful framing, just a burst of honesty
followed by the only promise that matters, which is that you are already
moving. It owns the lateness, explains the absurd cause in one breath,
and ends on momentum instead of excuses piling on excuses.

Keeping it to a single line is deliberate. A boss reading this at the
start of a workday does not need a short story; they need to know what
happened, that you know it looks bad, and that you are on your way.
Anything longer would sound like stalling, and stalling is precisely
the one thing a person who is already two hours late cannot afford.
"""

import os

# The entry itself: one breathless text, apologetic up front and
# already halfway out the door by the final word. It stays inside the
# bounty gate of 1 to 180 characters and under 25 words, landing at
# 129 characters across 22 words, so nothing needs trimming or padding.
ENTRY = "Boss sorry!! Woke up two hours late, dreamed I'd showered, dressed and answered your emails, my brain clocked in without me, omw!"


def output_directory():
    """Return where entry.txt belongs for this run.

    The harness may point MAKEFUN_OUTPUT_DIR at a scratch folder it
    controls; when nobody sets that variable we fall back to /output,
    which is the conventional drop spot for these little entries.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    """Persist the excuse as a single line and echo it to stdout.

    The folder is created on demand so a fresh environment never fails
    just because the output directory does not exist yet. A trailing
    newline keeps the file friendly to ordinary text tools, and the
    printed copy lets a human confirm the result without opening it.
    """
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    destination = os.path.join(directory, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
