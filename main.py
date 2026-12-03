#!/usr/bin/env python3
"""Write the Fridge Raid Breakfast recipe to OUTPUT_PATH.

Stdlib only. Default output is /output/entry.txt; --check validates
without writing; --quiet suppresses printing the recipe; --list
prints the recipe metadata instead of writing.
"""

import argparse
import os
import sys

RECIPE = """THE GOLDEN FRIDGE-RAID SCRAMBLE
10 minutes | 1 serving | about 35 g protein

Crispy edges, a creamy middle, and everything from one pan: eggs
scrambled soft over buttery oats, bread and frozen veg, finished
with cool yogurt.

INGREDIENTS
- 2 large eggs
- 150 g Greek yogurt
- 40 g rolled oats
- 1 slice bread, torn into bite-size pieces
- 80 g frozen mixed vegetables
- 1 tsp butter or oil
- Salt, pepper and a pinch of paprika

METHOD
1. Beat the eggs with a pinch of salt and pepper.
2. Melt the butter in a pan over medium heat. Add the frozen veg and fry for 2 minutes until hot and sizzling.
3. Stir in the oats and bread; cook 1 minute so they drink up the butter.
4. Pour in the eggs and stir gently for about 2 minutes, until just set and creamy.
5. Take off the heat, fold in the yogurt, dust with paprika and eat at once.
"""

MAX_CHARS = 1000


def validate(text):
    """Return an error string, or None when the text passes the gate."""
    if not text.strip():
        return "recipe is empty or whitespace only"
    if len(text) > MAX_CHARS:
        return "recipe is %d characters, over the %d limit" % (
            len(text),
            MAX_CHARS,
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "recipe is not valid UTF-8: %s" % exc
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the breakfast recipe.")
    parser.add_argument(
        "--output",
        default=os.environ.get("OUTPUT_PATH", "/output/entry.txt"),
        help="path to write entry.txt to (default: /output/entry.txt)",
    )
    parser.add_argument("--check", action="store_true",
                        help="validate only, do not write")
    parser.add_argument("--quiet", action="store_true",
                        help="do not print the recipe")
    parser.add_argument("--list", action="store_true",
                        help="print recipe metadata (name, time, servings, "
                        "protein, length) and exit")
    args = parser.parse_args(argv)

    text = RECIPE + "\n"
    error = validate(text)
    if error:
        print("error: %s (recipe length %d chars, limit %d)"
              % (error, len(text), MAX_CHARS), file=sys.stderr)
        return 1

    if args.list:
        print("name: The Golden Fridge-Raid Scramble")
        print("time: 10 minutes")
        print("servings: 1")
        print("protein: about 35 g per serving")
        print("characters: %d (limit %d)" % (len(text), MAX_CHARS))
        return 0

    if args.check:
        if not args.quiet:
            print("check ok: %d characters" % len(text))
        return 0

    parent = os.path.dirname(os.path.abspath(args.output))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(args.output, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(args.output, 0o644)

    with open(args.output, "rb") as fh:
        written = fh.read()
    if written != text.encode("utf-8"):
        print("error: written bytes differ from recipe text",
              file=sys.stderr)
        return 1

    if not args.quiet:
        print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
