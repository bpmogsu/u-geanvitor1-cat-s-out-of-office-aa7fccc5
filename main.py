"""Cat's Out-of-Office: writes the cat's auto-reply to /output/entry.txt."""

import os

# The reply, in the cat's own management voice: the human is away,
# the cat has taken the corner office (the warm keyboard), and every
# urgent matter gets the full feline triage before the 3 a.m. review.
AUTO_REPLY = (
    "Out of office: my human is on vacation, so I have promoted myself "
    "to management. Urgent emails will be knocked off the desk, sat on, "
    "and reviewed at 3 a.m."
)


def deliver_reply(destination="/output/entry.txt"):
    folder = os.path.dirname(destination)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(AUTO_REPLY + "\n")
    return AUTO_REPLY


if __name__ == "__main__":
    print(deliver_reply())
