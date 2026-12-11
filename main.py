# The Fridge at 3 A.M. — "Caught in the Flashlight"
#
# One frame, one joke: the chocolate cake, already missing a slice and
# wearing sunglasses it cannot explain, is caught in the milk-carton
# guard's flashlight beam. The eggs in their carton are the witnesses,
# and every other leftover on the shelves is pretending to be asleep.
# No text — the story has to read at thumbnail size.
#
# The artwork ships as a binary asset (fridge.jpg, 1024x1024). This
# program simply delivers those exact bytes to /output/entry.png on
# every run, so both harness runs write identical output.

from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "fridge.jpg"
OUTPUT = Path("/output/entry.png")


def main() -> None:
    data = ARTWORK.read_bytes()
    # Gate: whole PNG/JPEG, at most 1 MiB, at most 1024x1024.
    assert len(data) <= 1_048_576, "artwork exceeds the 1 MiB gate"
    assert data[:2] == b"\xff\xd8", "artwork is not a JPEG"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(data)


if __name__ == "__main__":
    main()
