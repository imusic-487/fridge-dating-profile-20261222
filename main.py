import os

ENTRY = (
    "I'm his fridge: he says he's ready to settle down, but with eleven "
    "soy-sauce packets and a fossilized lemon half, the only things he "
    "dates carefully are his leftovers."
)


def write_entry(path):
    """Write the entry text exactly, with no newline translation."""
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


def output_candidates():
    """Yield the preferred output path, then the repository fallback."""
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if output_dir:
        yield os.path.join(output_dir, "entry.txt")
    yield "entry.txt"


def main():
    candidates = list(output_candidates())
    for index, path in enumerate(candidates):
        try:
            write_entry(path)
            return
        except OSError:
            if index == len(candidates) - 1:
                raise


if __name__ == "__main__":
    main()
