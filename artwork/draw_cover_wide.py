"""16:10 encyclopedia cover, using the square cover's original pixel artwork.

Run with Python and Pillow. Exports 1600x1000, 800x500, and 400x250 PNGs.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

import draw_cover as square


ROOT = Path(__file__).resolve().parent
W, H = 400, 250
P = square.P
art = Image.new("RGB", (W, H), P["bg"])
d = ImageDraw.Draw(art)


def line(points, color, width=1):
    d.line(points, fill=P.get(color, color), width=width)


def rect(box, color):
    d.rectangle(box, fill=P.get(color, color))


def sparkle(x, y, color="border", radius=3):
    rect((x, y-radius, x+1, y+radius+1), color)
    rect((x-radius, y, x+radius+1, y+1), color)


def lettering(word, y, scale, top, bottom, center=318):
    mask = square.text_mask(word, scale)
    x = center-mask.width//2
    art.paste(P["ink_deep"], (x+2,y+3), mask)
    tile = Image.new("RGB", mask.size, P[top])
    td = ImageDraw.Draw(tile)
    td.rectangle((0,4*scale,mask.width,mask.height), fill=P[bottom])
    art.paste(tile, (x,y), mask)


# A landscape frame with discreet corner accents.
frame = [(13,6),(386,6),(394,14),(394,235),(386,243),(13,243),
         (5,235),(5,14),(13,6)]
line(frame, "border")
line([(16,8),(83,8)], "cocoa_shadow", 2)
line([(315,8),(383,8)], "pink_shadow", 2)
line([(16,241),(50,241)], "cocoa_shadow", 2)
line([(348,241),(383,241)], "pink_shadow", 2)

# Place the entire scene on the left at an exact 2x scale. The crop excludes
# the square cover's header, lower lettering, and outer frame.
scene = square.im.crop((4,16,122,91)).convert("RGB")
scene = scene.resize((236,150), Image.Resampling.NEAREST)
art.paste(scene, (17,49))

# A short ground line and a few square stars give the wider composition room.
line([(36,207),(53,207)], "border", 2)
line([(57,207),(181,207)], "border", 2)
line([(185,207),(221,207)], "border", 2)
rect((56,210,62,211), "field_lit")
rect((193,210,207,211), "field_lit")
sparkle(31,37,"border",3)
sparkle(138,35,"pink_shadow",2)
rect((93,28,95,30), "cocoa_shadow")
rect((187,39,189,41), "border")

# Chinese name for the domestic encyclopedia. Render at the font's small
# bitmap-like size, then enlarge the binary mask; no blurred text edges.
font_path = Path("C:/Windows/Fonts/simsun.ttc")
font = ImageFont.truetype(str(font_path), 12)
name = "手持无底桶"
box = font.getbbox(name)
label = Image.new("L", (box[2]-box[0],box[3]-box[1]))
ImageDraw.Draw(label).text((-box[0],-box[1]), name, font=font, fill=255)
label = label.point(lambda value: 255 if value >= 100 else 0)
label = label.resize((label.width*2,label.height*2),Image.Resampling.NEAREST)
label_x = 318-label.width//2
art.paste(P["ink_deep"], (label_x+2,59), label)
art.paste(P["cream"], (label_x,57), label)

# English name uses the same hand-drawn pixel alphabet as the square cover.
line([(275,91),(306,91)], "pink_shadow", 2)
line([(330,91),(361,91)], "pink_shadow", 2)
sparkle(318,90,"pink",2)
lettering(square.ENGLISH_WORDS[0], 108, 2, "cream", "gold")
lettering(square.ENGLISH_WORDS[1], 132, 2, "cream", "cream_shadow")
line([(285,138),(299,138)], "border", 2)
line([(337,138),(351,138)], "border", 2)
lettering(square.ENGLISH_WORDS[2], 157, 3, "pink_light", "pink")

# A small, pixel-drawn infinity mark echoes the bucket's void behavior.
line([(317,202),(313,198),(307,198),(303,202),(303,205),(307,209),
      (313,209),(317,205),(323,198),(329,198),(333,202),(333,205),
      (329,209),(323,209),(317,202)], "border", 2)
line([(316,201),(320,205)], "pink_shadow", 2)
rect((288,203,294,204), "border")
rect((343,203,349,204), "border")


if __name__ == "__main__":
    for factor in (1,2,4):
        width,height = W*factor,H*factor
        output = ROOT / f"openhand_in_bucket-cover-16x10-{width}x{height}.png"
        art.resize((width,height),Image.Resampling.NEAREST).save(output,optimize=True)
        print(output)
