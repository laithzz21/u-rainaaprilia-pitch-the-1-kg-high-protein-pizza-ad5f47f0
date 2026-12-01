#!/usr/bin/env python3
"""Print the 1 kg high-protein pizza pitch to stdout.

Standard library only. The entry text is 546 characters, inside the
kit gate of 1 to 600 characters of UTF-8 text.
"""

ENTRY = (
    "A whole kilo of pizza that eats like a cheat meal and works like meal prep. "
    "The base is a Greek-yogurt and flour crust, topped with 500 g of chicken breast, "
    "200 g of low-fat mozzarella, and a rich tomato sauce \u2014 about 200 g of protein in the "
    "whole pie, 50 g in every quarter. It bakes crisp in an ordinary home oven at 220\u00b0C, "
    "the cheese bubbles golden, the chicken stays juicy under the sauce. No protein powder, "
    "no weird flour, nothing you can't buy at any supermarket. Slice it, share it, or eat "
    "the lot: it tastes like pizza night, not a diet."
)


MAX_CHARS = 600  # kit gate: entry.txt must be 1 to 600 UTF-8 characters
MIN_CHARS = 1


def validate(text):
    """Check the entry against the kit gate; raise ValueError if it fails."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    text.encode("utf-8")  # must be valid UTF-8
    return text


# Short safe fallback, used only if the full pitch ever fails the gate.
FALLBACK = (
    "A whole kilo of high-protein pizza: Greek-yogurt crust, 500 g chicken breast, "
    "200 g low-fat mozzarella, rich tomato sauce — about 200 g of protein in one pie. "
    "Crisp in a home oven, it tastes like pizza night, not a diet."
)


def build_entry():
    """Return the pitch, falling back to a short safe text if it ever fails the gate."""
    try:
        return validate(ENTRY)
    except ValueError:
        return validate(FALLBACK)


def main():
    print(build_entry())


if __name__ == "__main__":
    main()
