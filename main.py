#!/usr/bin/env python3
"""Write the kitchen-perfumery recipe to entry.txt.

Output directory: $MAKEFUN_OUTPUT_DIR if set and non-empty, otherwise /output.
The write is atomic and durable (temp file in the same directory, fsynced
before os.replace, then the directory is fsynced) and the resulting file
has mode 0644. Standard library only.
"""

import os
import tempfile

RECIPE = (
    "Golden Hour, an original inspired-by blend (one 10 ml bottle): "
    "8.5 g perfumer's alcohol plus skin-safe fragrance oils. "
    "Base: musk 2 drops, vanilla 2, cedar 1, "
    "blackberry 1. Heart: jasmine 3, lily-of-the-valley 2, tuberose 2, "
    "freesia 1, rose 1, orchid 1, plum 1, violet 1. Top: pear 2, melon 1, "
    "magnolia 2, peach 1, mandarin 2, bergamot 2. "
    "Add the base drops to the alcohol and swirl, then the heart, then the "
    "top, swirling gently after each layer. Cap, shake once, and let it "
    "macerate in a dark cupboard for 2 weeks, shaking every few days; "
    "label and date the bottle. "
    "Patch-test one drop inside your elbow and wait 24 hours before wearing; "
    "stop if it itches or reddens."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")

    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(RECIPE + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
        dir_fd = os.open(output_dir, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
