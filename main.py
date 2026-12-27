# Umbrella excuse entry: a personified umbrella defends itself for breaking in a storm.
import os

SENTENCE = (
    "I didn't break, I heroically folded after a sideways gust shoved me "
    "into a puddle while you sprinted for the bus and used me as a parachute, "
    "a shield, and apparently a jousting lance."
)


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
