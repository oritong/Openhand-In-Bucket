"""Hand-drawn 128 px cover, exported with nearest-neighbor scaling.

Run with Python + Pillow. Botania's original item sprite is in references/.
The fox illustration and the lettering are drawn below, without an image model.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter


ROOT = Path(__file__).resolve().parent
SIZE = 128
MOD_NAME = "Openhand in Bucket"
ENGLISH_WORDS = MOD_NAME.upper().split()
P = {
    "bg": "#211B35",
    "border": "#574062",
    "field": "#30243F",
    "field_lit": "#3B2B4B",
    "ink": "#451E42",
    "ink_deep": "#291A32",
    "fur": "#F8B178",
    "fur_light": "#FFD19C",
    "fur_shadow": "#DE9068",
    "cocoa": "#AF6A68",
    "cocoa_light": "#CF9081",
    "cocoa_shadow": "#814653",
    "cream": "#FFF0D8",
    "cream_shadow": "#EFC6A5",
    "gold": "#F7D291",
    "gold_shadow": "#C79A76",
    "cyan": "#83DED9",
    "cyan_shadow": "#4E969F",
    "cyan_light": "#D9FFF2",
    "yellow": "#FFDE76",
    "pink": "#F45CAF",
    "pink_light": "#FFB3DE",
    "pink_shadow": "#A32771",
}

im = Image.new("RGBA", (SIZE, SIZE), P["bg"])
d = ImageDraw.Draw(im)


def color(c):
    return P.get(c, c)


def poly(points, fill, outline=None):
    d.polygon(points, fill=color(fill))
    if outline:
        d.line(points + [points[0]], fill=color(outline), width=1)


def rect(box, fill):
    d.rectangle(box, fill=color(fill))


def line(points, fill, width=1):
    d.line(points, fill=color(fill), width=width)


def sparkle(x, y, c="cream", r=2):
    rect((x, y-r, x, y+r), c)
    rect((x-r, y, x+r, y), c)


# A compact 5 x 7 alphabet; all title lettering stays aligned to the pixel grid.
FONT = {
    " ": ["00000"] * 7,
    "A": ["01110", "11011", "11011", "11111", "11011", "11011", "11011"],
    "B": ["11110", "11011", "11011", "11110", "11011", "11011", "11110"],
    "C": ["01111", "11000", "11000", "11000", "11000", "11000", "01111"],
    "D": ["11110", "11011", "11011", "11011", "11011", "11011", "11110"],
    "E": ["11111", "11000", "11000", "11110", "11000", "11000", "11111"],
    "H": ["11011", "11011", "11011", "11111", "11011", "11011", "11011"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "K": ["11011", "11011", "11110", "11100", "11110", "11011", "11011"],
    "L": ["11000", "11000", "11000", "11000", "11000", "11000", "11111"],
    "M": ["10001", "11011", "11111", "10101", "10001", "10001", "10001"],
    "N": ["11001", "11101", "11101", "11011", "11011", "11011", "11001"],
    "O": ["01110", "11011", "11011", "11011", "11011", "11011", "01110"],
    "P": ["11110", "11011", "11011", "11110", "11000", "11000", "11000"],
    "S": ["01111", "11000", "11000", "01110", "00011", "00011", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["11011", "11011", "11011", "11011", "11011", "11011", "01110"],
}


def text_mask(text, scale=1):
    mask = Image.new("L", (len(text)*6*scale-scale, 7*scale))
    md = ImageDraw.Draw(mask)
    for i, letter in enumerate(text):
        for row, bits in enumerate(FONT[letter]):
            for col, bit in enumerate(bits):
                if bit == "1":
                    x = (i*6+col)*scale
                    y = row*scale
                    md.rectangle((x, y, x+scale-1, y+scale-1), fill=255)
    return mask


def title(text, y, scale, top, bottom, shadow="ink_deep"):
    mask = text_mask(text, scale)
    x = (SIZE-mask.width)//2
    im.paste(color(shadow), (x+1, y+2), mask)
    tile = Image.new("RGBA", mask.size, color(top))
    td = ImageDraw.Draw(tile)
    td.rectangle((0, 4*scale, mask.width, mask.height), fill=color(bottom))
    im.paste(tile, (x, y), mask)


# Quiet frame and a broad, stepped backdrop distinguish the silhouette at 128 px.
poly([(6,2),(121,2),(125,6),(125,121),(121,125),(6,125),(2,121),(2,6)], "bg", "border")
line([(8,3),(43,3)], "cocoa_shadow")
line([(85,3),(119,3)], "pink_shadow")
poly([(38,21),(82,21),(82,25),(96,25),(96,31),(106,31),(106,40),
      (112,40),(112,70),(106,70),(106,80),(95,80),(95,86),(37,86),
      (37,82),(24,82),(24,72),(18,72),(18,47),(23,47),(23,35),
      (29,35),(29,28),(38,28)], "field")
poly([(76,29),(92,29),(92,35),(102,35),(102,43),(107,43),(107,73),
      (98,73),(98,79),(79,79),(79,73),(87,73),(87,39),(76,39)], "field_lit")

# A small decorative header leaves the complete name together below the scene.
line([(29,10),(54,10)], "pink_shadow")
line([(72,10),(98,10)], "pink_shadow")
sparkle(63,10,"pink",2)
rect((57,10,58,10), "pink")
rect((68,10,69,10), "pink")

# Restrained background sparks; the cyan arc will be the only moving element.
sparkle(15,38,"border",2)
sparkle(84,23,"pink_light",2)
rect((15,22,16,23), "cocoa_shadow")
rect((113,61,114,62), "border")
rect((15,91,27,91), "border")
rect((103,90,112,90), "border")

# Ground/contact shadow.
poly([(20,84),(35,82),(93,82),(112,85),(112,88),(90,90),(25,90),(17,87)], "ink_deep")

# Fluffy tail behind the fox, with a cocoa-colored tip.
poly([(24,59),(21,63),(16,62),(12,57),(8,62),(7,67),(6,72),(8,80),
      (13,86),(20,89),(27,89),(34,85),(38,78),(34,70),(30,66)], "fur", "ink")
poly([(12,57),(8,62),(7,67),(6,72),(8,77),(13,77),(12,73),(18,75),
      (17,70),(23,71),(21,65),(16,62)], "cocoa", "ink")
poly([(9,78),(14,83),(21,86),(28,85),(32,82),(31,85),(27,87),(20,87),(14,84)], "fur_shadow")
line([(10,66),(10,70)], "cocoa_light")

# Body and feet.
poly([(39,58),(61,59),(68,65),(72,73),(70,79),(66,85),(63,89),
      (54,89),(50,84),(44,84),(42,89),(32,89),(29,85),(31,73),(32,65)], "fur", "ink")
poly([(62,65),(67,69),(69,76),(65,82),(62,84),(57,83),(62,76)], "fur_shadow")
poly([(44,72),(51,70),(58,77),(55,83),(50,85),(43,81),(41,77)], "cream")
poly([(31,83),(36,81),(43,84),(43,87),(40,89),(32,89),(29,87)], "cocoa", "ink")
poly([(56,83),(62,81),(66,84),(66,87),(63,89),(55,89),(53,87)], "cocoa", "ink")
line([(34,85),(34,87)], "cocoa_shadow")
line([(38,85),(38,87)], "cocoa_shadow")
line([(58,85),(58,87)], "cocoa_shadow")
line([(62,85),(62,87)], "cocoa_shadow")

# Far arm tucked against the chest.
poly([(32,65),(27,69),(26,74),(28,78),(34,79),(39,75),(39,69)], "fur", "ink")
poly([(27,73),(31,72),(36,75),(35,78),(30,79),(27,76)], "cocoa", "ink")
line([(29,75),(31,76)], "cocoa_light")

# Tall fox ears. Hard, stepped silhouettes replace soft brush outlines.
poly([(23,37),(20,29),(19,19),(20,17),(23,17),(31,21),(39,27),(39,37)], "fur", "ink")
poly([(20,18),(24,18),(31,22),(33,25),(27,25),(24,23),(22,23),(22,30),(20,27)], "cocoa")
poly([(23,25),(28,28),(34,32),(33,37),(26,33)], "cream")
poly([(58,31),(63,24),(73,17),(78,16),(77,22),(75,29),(72,36),(68,39)], "fur", "ink")
poly([(68,21),(75,17),(77,17),(76,23),(73,28),(67,29)], "cocoa")
poly([(72,27),(74,23),(74,29),(70,35),(64,37),(65,31)], "cream")

# Face with cheek tufts, a little asymmetric forelock, and warm flat shading.
poly([(34,29),(41,27),(44,23),(51,23),(47,27),(54,26),(58,27),(64,28),
      (71,32),(74,38),(74,45),(79,46),(75,49),(78,51),(73,54),
      (74,57),(68,60),(61,63),(38,63),(31,60),(26,57),(24,57),
      (26,54),(22,52),(25,50),(22,47),(26,46),(25,39),(28,33)], "fur", "ink")
poly([(28,34),(33,30),(40,29),(38,32),(31,36),(29,42),(28,47),(26,45),(27,38)], "fur_light")
poly([(71,39),(73,43),(73,46),(77,47),(72,49),(75,51),(70,53),
      (71,56),(66,59),(58,61),(60,63),(68,60),(74,57),(73,54),
      (78,51),(75,49),(79,46),(74,45),(74,40)], "fur_shadow")

# Aviator goggles: cocoa strap, square gold rims, two teal lenses.
poly([(26,34),(28,30),(37,28),(46,29),(52,29),(57,28),(68,29),(72,32),
      (73,38),(71,41),(64,42),(55,40),(51,36),(47,36),(43,40),
      (33,41),(27,38)], "cocoa_shadow", "ink")
rect((25,34,28,39), "gold_shadow")
rect((71,34,74,39), "gold_shadow")
poly([(30,31),(34,29),(42,29),(46,32),(46,36),(42,39),(33,39),(29,36),(29,33)], "gold", "ink")
poly([(32,32),(35,31),(41,31),(44,33),(44,35),(41,37),(34,37),(31,35)], "cyan_shadow")
poly([(33,32),(35,31),(41,31),(43,33),(43,35),(40,37),(34,37),(32,35)], "cyan")
line([(37,31),(34,36)], "cream", 2)
rect((41,32,41,33), "cyan_light")
poly([(54,32),(57,29),(65,29),(69,32),(70,35),(68,39),(60,40),(55,37)], "gold", "ink")
poly([(56,33),(59,31),(64,31),(67,33),(68,35),(66,37),(61,38),(57,36)], "cyan_shadow")
poly([(57,33),(60,31),(64,31),(66,33),(67,35),(65,37),(61,37),(58,36)], "cyan")
line([(62,31),(59,36)], "cream", 2)
rect((65,33,65,34), "cyan_light")
rect((48,31,51,33), "cocoa")
rect((47,34,53,35), "cocoa_light")

# Forehead mark and cheeks.
poly([(50,37),(52,40),(50,43),(48,40)], "cream")
rect((44,40,45,41), "cream")
rect((55,40,56,41), "cream")
poly([(26,50),(30,51),(33,54),(40,55),(49,57),(57,55),(67,54),
      (71,51),(74,50),(72,54),(69,57),(62,60),(40,61),(32,58),(28,55)], "cream")
rect((29,53,32,54), "cream_shadow")
rect((68,53,70,54), "cream_shadow")


def eye(x, y, iris):
    poly([(x+3,y),(x+8,y),(x+10,y+2),(x+11,y+5),(x+10,y+11),
          (x+8,y+13),(x+3,y+13),(x+1,y+11),(x,y+5),(x+1,y+2)], "ink")
    poly([(x+2,y+8),(x+9,y+8),(x+9,y+11),(x+7,y+12),
          (x+4,y+12),(x+2,y+10)], iris)
    # Five-point sparkle, kept broad enough to survive the small thumbnail.
    poly([(x+5,y+2),(x+7,y+5),(x+10,y+5),(x+8,y+8),(x+8,y+10),
          (x+5,y+9),(x+3,y+10),(x+3,y+7),(x+1,y+5),(x+4,y+5)], "cream")
    rect((x+5,y+11,x+6,y+11), "cream")


eye(32,42,"cyan")
eye(56,42,"yellow")
poly([(46,55),(49,53),(53,55),(51,57),(48,57)], "cocoa_shadow")
rect((48,54,50,54), "cocoa_light")
line([(49,57),(49,59),(47,60),(45,59)], "ink")
line([(49,59),(52,60),(54,58)], "ink")
rect((50,60,51,61), "pink")

# Featherlike cream ruff, simplified to a few generous pixel clusters.
poly([(33,60),(39,63),(46,63),(50,62),(54,64),(61,62),(68,61),
      (66,66),(61,66),(63,70),(58,69),(56,73),(51,71),(47,73),
      (45,70),(41,71),(40,68),(35,68),(36,65),(32,63)], "cream", "ink")
poly([(34,64),(39,65),(39,68),(43,68),(43,70),(46,69),(47,71),
      (50,70),(48,72),(45,70),(41,71),(40,68),(35,68),(36,65)], "cream_shadow")
rect((49,65,50,66), "cocoa")
rect((46,66,47,67), "cocoa")
rect((53,66,54,67), "cocoa")
poly([(48,68),(51,67),(54,69),(51,71),(48,70)], "cocoa")

# Near arm reaches forward to support the bottomless bucket.
poly([(66,66),(72,68),(77,66),(82,66),(84,70),(82,75),(75,78),
      (69,78),(64,74),(62,70)], "fur", "ink")
poly([(67,74),(74,75),(80,72),(82,73),(77,76),(71,77)], "fur_shadow")

# Liquid arc: blue water curls into the open top instead of filling the bucket.
poly([(112,20),(115,20),(116,23),(115,25),(112,25),(110,23)], "cyan_shadow")
rect((112,20,113,23), "cyan_light")
poly([(111,29),(114,28),(115,31),(113,34),(110,34),(109,32)], "cyan")
rect((110,30,111,31), "cyan_light")
poly([(107,35),(111,35),(111,38),(107,41),(101,43),(97,48),
      (93,48),(95,43),(101,39),(105,38)], "cyan_shadow")
poly([(107,35),(109,35),(109,38),(105,40),(100,42),(96,47),
      (94,47),(98,41),(103,39),(105,37)], "cyan")
line([(106,36),(105,38),(101,40)], "cyan_light")
rect((118,32,119,33), "cyan_shadow")
rect((111,42,112,43), "cyan")

# Original Botania sprite: integer scaling preserves every recognizable color.
bucket = Image.open(ROOT / "references" / "open_bucket.png").convert("RGBA")
bucket = bucket.crop(bucket.getbbox())
bucket = bucket.resize((bucket.width*3,bucket.height*3), Image.Resampling.NEAREST)
bx, by = 78, 46
silhouette = Image.new("L", (SIZE,SIZE))
silhouette.paste(bucket.getchannel("A"), (bx,by))
outline = silhouette.filter(ImageFilter.MaxFilter(3))
shadow = Image.new("L", (SIZE,SIZE))
shadow.paste(bucket.getchannel("A"), (bx+2,by+3))
im.paste(color("ink_deep"), (0,0), shadow)
im.paste(color("pink_light"), (0,0), outline)
im.alpha_composite(bucket, (bx,by))
d = ImageDraw.Draw(im)

# The last falling drop remains inside the open mouth; the rest of the bucket
# is the unaltered sprite. Small pink pixels show the liquid disappearing.
rect((94,48,96,50), "cyan")
rect((95,48,95,49), "cyan_light")
rect((93,53,94,54), "pink_light")
rect((98,55,98,55), "pink")
sparkle(115,51,"pink_light",2)
sparkle(75,45,"cream",1)

# Cocoa paw wraps around the left edge, grounding the large item in the hand.
poly([(78,68),(82,68),(84,70),(84,73),(82,76),(78,76),(76,74),(76,70)], "cocoa", "ink")
rect((78,69,80,69), "cocoa_light")
line([(81,70),(82,72)], "cocoa_shadow")
line([(78,73),(81,73)], "cocoa_shadow")

# Main title: big letterforms occupy the full width with a cream/pink split.
title(ENGLISH_WORDS[0], 93, 2, "cream", "gold")
title(" ".join(ENGLISH_WORDS[1:]), 110, 2, "pink_light", "pink")


def export():
    art = im.convert("RGB")
    for size in (128,256,1024):
        art.resize((size,size), Image.Resampling.NEAREST).save(
            ROOT / f"openhand_in_bucket-cover-{size}.png", optimize=True
        )
    # A useful side-by-side visual check at actual thumbnail and full cover size.
    sheet = Image.new("RGB", (816,560), "#14121C")
    sheet.paste(art.resize((512,512),Image.Resampling.NEAREST),(24,24))
    sheet.paste(art.resize((256,256),Image.Resampling.NEAREST),(552,24))
    sheet.paste(art,(552,304))
    sheet.paste(art.resize((64,64),Image.Resampling.NEAREST),(704,304))
    sheet.save(ROOT / "cover-preview.png")
    print(ROOT / "openhand_in_bucket-cover-1024.png")


if __name__ == "__main__":
    export()
