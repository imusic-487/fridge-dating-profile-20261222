import os

ENTRY = (
    "I'm his fridge: he says he's ready to settle down, but with eleven "
    "soy-sauce packets and a fossilized lemon half, the only things he "
    "dates carefully are his leftovers."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        try:
            with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(ENTRY)
            return
        except OSError:
            pass
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
