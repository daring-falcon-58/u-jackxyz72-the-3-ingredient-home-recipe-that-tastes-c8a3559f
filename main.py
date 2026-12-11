"""One line: a 3-ingredient home recipe that tastes expensive.

Milk-braised pork (maiale al latte) is the pick because it turns the
cheapest cut and a litre of milk into a fine-dining sauce: the milk
curdles on purpose and the curds fry golden in the pork fat. The field
is saturated with butter/lemon/miso/chicken lines, so this goes where
almost nobody went (pork and milk are rare in the live entries) while
staying exact: 1kg, 1L, 3 hours, and one trick — never boil it.
"""

import os

LINE = (
    "Barely simmer 1kg pork shoulder in 1L milk with sage for 3 hours "
    "until the curds turn golden and nutty; the trick is never boiling "
    "it \u2014 restraint."
)


def main() -> None:
    # Gate guard: one line, 1-160 characters, naming pork shoulder, milk
    # and sage plus the never-boil trick. Fail loudly rather than ship
    # an invalid entry if the line is ever edited past the limit.
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    for word in ("pork shoulder", "milk", "sage", "never boiling"):
        assert word in LINE, word
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
