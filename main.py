"""One sentence, one steaming bowl: a ramen recipe told by its broth clock."""

import os
import stat

# Each entry is one beat of the cooking, in the order the pot demands.
BROTH_CLOCK = (
    "simmer pork bones, ginger, scallion 8 hours into milky broth",
    "season with soy-mirin tare, black garlic oil",
    "boil alkaline noodles 90 seconds",
    "add chashu, jammy ajitama, nori, negi",
    "slurp steaming",
)

CHAR_BUDGET = 200


def compose_recipe(beats):
    """Stitch the beats into a single breath, capitalised and full-stopped."""
    sentence = "; ".join(beats)
    return sentence[0].upper() + sentence[1:] + "."


def check_recipe(sentence):
    """Refuse anything that is not exactly one short line."""
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("recipe spilled onto a second line")
    if len(sentence) > CHAR_BUDGET:
        raise ValueError(f"recipe is {len(sentence)} chars, budget is {CHAR_BUDGET}")
    if not sentence.endswith("."):
        raise ValueError("recipe must land on a full stop")
    return sentence


def deliver(sentence):
    """Write the line where the grader reads it, readable by everyone."""
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = os.path.join(os.getcwd(), "output")
        os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(sentence + "\n")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return target


def main():
    line = check_recipe(compose_recipe(BROTH_CLOCK))
    where = deliver(line)
    print(f"{len(line)} chars -> {where}")
    print(line)


if __name__ == "__main__":
    main()
