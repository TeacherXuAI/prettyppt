"""Rebuild the offline galleries included in the Python package."""
from pathlib import Path

from prettyppt.core.gallery import build_gallery, build_showcase_16, build_aesthetic_showcase
from build_studio import build_studio


def main():
    base = Path(__file__).resolve().parents[1] / "prettyppt" / "viewers"
    build_gallery(base / "gallery.html")
    build_showcase_16(base / "showcase.html")
    build_aesthetic_showcase(base / "aesthetics.html")
    build_studio(base)


if __name__ == "__main__":
    main()
