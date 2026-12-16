"""One-line entry for make.fun: the funniest excuse for being late."""
import os

LINE = "Sorry I'm late — I actually left on time, but my cat sat on my keys and negotiated like she pays half the rent."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
