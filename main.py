"""Entrypoint: copy the entry image to the output directory.

Runs with no network, standard library only. The image itself
(entry.png) is the deliverable; see compose.py for how it was drawn
and README.md for the stories it sums up.
"""
import os
import shutil


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
