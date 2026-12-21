"""Santa's Late Delivery Excuse - one line to /output/entry.txt.

Candidates drafted fresh for this bounty:
1. "Sorry I'm late - you were down as 'nice', then your group chat
   leaked, and I had to re-wrap this from coal at 40,000 feet."
   CHOSEN: sly Santa voice, modern specific detail, fast twist -
   the recipient nearly got coal, and Santa says it to their face.
2. "Sorry - I got here at midnight, but your dog had my trouser leg
   and we negotiated six hours over one mince pie."
   Rejected: warm and visual, but the dog gag is well worn and the
   turn lands slower than candidate 1.
3. "Sorry - your wish list was a shared doc and 47 elves left
   comments before anyone approved 'a pony, but house-trained'."
   Rejected: fresh workplace angle, but Santa sounds like an office
   manager and the excuse is about the list, not the lateness.
"""

import os

LINE = (
    "Sorry I'm late \u2014 you were down as 'nice', then your group chat "
    "leaked, and I had to re-wrap this from coal at 40,000 feet."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
