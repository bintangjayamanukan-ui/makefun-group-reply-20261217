"""The One Reply That Ends Any Group-Chat Argument entry.

Writes one message of 25 words or fewer designed to end a heated
group chat, to entry.txt in the output directory.
"""

import os

REPLY = (
    "Ruling: next reply hosts dinner, pays for it, and explains "
    "this entire chat to Grandma. Choose wisely."
)


def candidate_folders():
    picked = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if picked:
        yield picked
    yield "/output"
    yield os.getcwd()


def main():
    message = " ".join(REPLY.split())
    if len(message.split()) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(message.split())}")
    if not 1 <= len(message) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(message)}")
    failure = None
    for folder in candidate_folders():
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(message + "\n")
            return
        except OSError as exc:
            failure = exc
    raise failure


if __name__ == "__main__":
    main()
