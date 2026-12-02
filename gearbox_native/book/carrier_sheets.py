"""Bench reference sheets from the same native renders as the assembly booklet."""
from PIL import Image, ImageDraw, ImageFont, ImageOps


def write(output, data):
    raw = output / "render/raw"
    ink, muted = "#202b30", "#425457"
    title = ImageFont.truetype("segoeuib.ttf", 40)
    heading = ImageFont.truetype("segoeuib.ttf", 25)
    caption = ImageFont.truetype("segoeui.ttf", 21)
    code = ImageFont.truetype("consola.ttf", 17)

    def picture(sheet, filename, bounds):
        x, y, w, h = bounds
        with Image.open(raw / filename) as original:
            im = ImageOps.contain(original.convert("RGBA"), (w, h))
        sheet.paste(im, (x + (w-im.width)//2, y + (h-im.height)//2), im)

    sheet = Image.new("RGB", (1340, 720), "#fffdf9")
    draw = ImageDraw.Draw(sheet)
    draw.text((34, 18), "Matching the nut carriers", font=title, fill=ink)
    for col, label in enumerate(("Thin tray · step 4", "Cover · step 6", "One-piece carrier · step 15")):
        draw.text((235 + 365*col, 97), label, font=heading, fill=ink)
    rows = [
        ("6704 shaft", "4 mounting nuts", ("shaft_mount_upper_nut_tray", "shaft_mount_upper", "shaft_mount_lower")),
        ("6810 carrier", "8 mounting nuts", ("carrier_top_nut_tray", "carrier_top", "carrier_bottom")),
    ]
    for row, (label, nuts, names) in enumerate(rows):
        y = 144 + 278*row
        draw.line((32, y, 1308, y), fill="#c7d0cc", width=2)
        draw.text((34, y+84), label, font=heading, fill=ink)
        draw.text((34, y+124), nuts, font=caption, fill=muted)
        for col, name in enumerate(names):
            x = 235 + 365*col
            picture(sheet, f"part_{name}.png", (x, y+13, 300, 164))
            draw.text((x, y+185), data["parts"][name]["colour"].capitalize(), font=heading, fill=ink)
            draw.text((x, y+222), name, font=code, fill=muted)
    sheet.save(output / "nut_carriers.png")

    sheet = Image.new("RGB", (1340, 940), "#fffdf9")
    draw = ImageDraw.Draw(sheet)
    draw.text((34, 16), f"Loading the nut carriers · {int(data['parameters']['ring_count'])}:1", font=title, fill=ink)
    for i, (step, note) in enumerate((
        (4, "Slide both thin trays on with the pockets facing up."),
        (5, "Load four nuts into black and eight into teal."),
        (6, "Lower each yellow cover over its matching tray."),
        (15, "Fit the one-piece black and teal carriers, pockets up."),
    )):
        x, y = 34 + (i%2)*658, 91 + (i//2)*420
        draw.line((x, y, x+612, y), fill="#c7d0cc", width=2)
        draw.text((x, y+9), f"Step {step}", font=heading, fill=ink)
        picture(sheet, f"step_{step:02d}.png", (x, y+48, 612, 301))
        draw.text((x, y+358), note, font=caption, fill=muted)
    sheet.save(output / "nut_carrier_steps.png")
