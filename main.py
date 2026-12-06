"""Sum up 6 December's world news in one image.

The entry image is built by build_image.py (PIL, DejaVu fonts) from the
verified top stories of Sunday 6 December 2026 and stored in this
repository as entry.png.  This program is the simplest valid entry the
competition allows: it copies that image to /output/entry.png.

It runs with no network and writes the same bytes on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(HERE, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
