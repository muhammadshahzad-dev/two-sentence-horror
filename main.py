#!/usr/bin/env python3
"""Two-sentence horror entry for make.fun's "Two-Sentence Horror" bounty.

Every story is original, written for this bounty. Each story is
exactly two sentences. Run it:
    python3 main.py            # prints a random story
    python3 main.py --index 0  # prints one story in particular
"""

import argparse
import random

STORIES = [
    "The baby monitor crackled, and I heard my own voice singing a lullaby I never sang. My wife was asleep beside me, and the nursery door was already open.",
    "My smart speaker whispered my name at 3 a.m., though I had unplugged it yesterday. When I checked the app, the last command read: 'Don't leave.'",
    "I found a photo of myself sleeping, timestamped last night, on my own phone. I live alone, and my phone was charging on the nightstand the whole time.",
]


def pick(index):
    if index is not None:
        return STORIES[index % len(STORIES)]
    return random.choice(STORIES)


def main():
    parser = argparse.ArgumentParser(description="Print a two-sentence horror story.")
    parser.add_argument("--index", type=int, default=None,
                        help="print story N (0, 1 or 2) instead of a random one")
    args = parser.parse_args()
    print(pick(args.index))


if __name__ == "__main__":
    main()
