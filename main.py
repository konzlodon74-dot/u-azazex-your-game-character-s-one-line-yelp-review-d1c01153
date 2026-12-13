import os

LINE = (
    "★☆☆☆☆ Skipped my death cutscene, then respawned me into the "
    "same boss 47 times. I am not the hero. I am his unpaid crash-test dummy."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
