import os
from pathlib import Path

from PIL import ImageFont


def calendar_font(size, chinese=False):
    variable = "CALENDAR_CJK_FONT" if chinese else "CALENDAR_SERIF_FONT"
    default_name = "simsun.ttc" if chinese else "times.ttf"
    directory = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
    filename = os.environ.get(variable) or str(directory / default_name)
    try:
        return ImageFont.truetype(filename, size)
    except OSError as exc:
        raise ValueError(f"Set {variable} to a readable font file: {filename}") from exc
