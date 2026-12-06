"""Render a portrait photo calendar from a UTF-8 JSON specification."""
import calendar
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
from fonts import calendar_font
from calendar_photo_info import draw_photo_info


def draw_week_grid(image, year, month, accent, ink):
    draw = ImageDraw.Draw(image)
    number = calendar_font(27)
    columns = [74 + col * 82 for col in range(7)]
    weeks = calendar.Calendar(0).monthdayscalendar(year, month)
    first_baseline = min(1598, 1762 - 35 * (len(weeks) - 1))
    for row, week in enumerate(weeks):
        for col, day in enumerate(week):
            if day:
                draw.text((columns[col], first_baseline + 35*row), str(day), font=number,
                          anchor="ms", fill=accent if col >= 5 else ink)


def with_bleed(image, margin=36):
    width, height = image.size
    strip = Image.new("RGB", (width + 2 * margin, height))
    strip.paste(image, (margin, 0))
    strip.paste(ImageOps.mirror(image.crop((0, 0, margin, height))))
    strip.paste(ImageOps.mirror(image.crop((width-margin, 0, width, height))), (width+margin, 0))
    result = Image.new("RGB", (strip.width, height + 2 * margin))
    result.paste(strip, (0, margin))
    result.paste(ImageOps.flip(strip.crop((0, 0, strip.width, margin))))
    result.paste(ImageOps.flip(strip.crop((0, height-margin, strip.width, height))), (0, height+margin))
    return result


def render(path):
    spec = json.loads(path.read_text(encoding="utf-8-sig"))
    year, month = spec["year"], spec["month"]
    paper = "#f1f0eb"
    image = Image.new("RGB", (900, 1800), paper)
    focus = (spec.get("focus_x", .5), spec.get("focus_y", .5))
    with Image.open(path.parent / spec["photo"]) as source:
        photo = ImageOps.exif_transpose(source).convert("RGB")
        image.paste(ImageOps.fit(photo, (900, 1236), centering=focus))
    with Image.open(path.parent / spec["map_image"]) as source:
        gray = ImageOps.fit(source.convert("L"), (583, 564))
        relief = ImageOps.colorize(ImageOps.autocontrast(gray), "#b7b6ae", paper)
    mask = Image.new("L", (583, 1))
    ramp = [min(1, x / 450) for x in range(583)]
    mask.putdata([round(255*t*t*(3-2*t)) for t in ramp])
    image.paste(relief, (317, 1236), mask.resize(relief.size))
    draw = ImageDraw.Draw(image)

    def label(x, y, text, size, color, anchor="ls", chinese=False):
        font = calendar_font(size, chinese)
        draw.text((x, y), text, font=font, fill=color, anchor=anchor)

    names = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()
    label(44, 120, names[month-1] + ".", 104, "white")
    label(50, 168, str(year), 33, "white")
    months = "壹 贰 叁 肆 伍 陆 柒 捌 玖 拾 拾壹 拾贰".split()
    label(854, 112, months[month-1], 76, "white", "rs", True)
    draw_photo_info(image, **{k: spec[k] for k in
        ("brand","model","exposure","location","longitude","latitude","lens_model")})
    for i, color in enumerate((spec["accent"], spec["dark"])):
        y = 1291 + i*29
        draw.rectangle((727,y,855,y+24), fill=color)
        label(847,y+19,color,19,"white","rs")
    draw_week_grid(image, year, month, spec["accent"], spec["dark"])
    sources = {(path.parent / spec[key]).resolve() for key in ("photo", "map_image")}
    destinations = [(path.parent / spec[key]).resolve() for key in ("output", "print_output") if key in spec]
    if sources.intersection(destinations) or len(set(destinations)) != len(destinations):
        raise ValueError("Choose distinct input and output files.")
    image.save(path.parent / spec["output"], format="JPEG", quality=97,
               subsampling=0, dpi=(300,300))
    if "print_output" in spec:
        with_bleed(image).save(destinations[1], format="JPEG", quality=97,
                               subsampling=0, dpi=(300, 300))


if __name__ == "__main__":
    render(Path(sys.argv[1]))
