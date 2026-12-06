"""Photo and lens information block for the 900 x 1800 portrait calendar."""
from PIL import ImageDraw
from fonts import calendar_font as font


def draw_photo_info(image, brand, model, exposure, location, longitude, latitude, *, lens_model=None):
    draw = ImageDraw.Draw(image)
    ink = "#18252b"

    camera_font = font(28)
    draw.text((45, 1314), brand, font=camera_font,
              fill="#e30613" if brand == "Leica" else ink, anchor="ls")
    model_x = 45 + camera_font.getlength(brand + " ")
    draw.text((model_x, 1314), model, font=camera_font, fill=ink, anchor="ls")
    offset = 36 if lens_model else 0
    if lens_model:
        draw.text((45, 1352), lens_model.upper(), font=font(25), fill=ink, anchor="ls")
    draw.text((45, 1352 + offset), exposure, font=font(25), fill=ink, anchor="ls")
    draw.text((45, 1414 + offset), location, font=font(25), fill=ink, anchor="ls")
    coords = (f"{abs(longitude):.6f}\N{DEGREE SIGN} {'E' if longitude >= 0 else 'W'}"
              f"   /   {abs(latitude):.6f}\N{DEGREE SIGN} {'N' if latitude >= 0 else 'S'}")
    draw.text((45, 1450 + offset), coords, font=font(23), fill=ink, anchor="ls")
