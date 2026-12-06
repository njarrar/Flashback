"""Makes the App Store creative assets (iOS 27 and later) for each store language, from
the raw App Store screenshots:

    header.jpg           21:9, 3840 x 1646, the product page header
    search-results.jpg   3:2, 3840 x 2560, the search results image (Apple Ads uses it too)

    python creative.py <raw shots> <out>

<raw shots> is the same folder frame.py reads. The words are the first headline in
app-store/listing/<locale>/captions.txt and the line under it. Apple's iPhone views cut
the header's edges and put buttons on its top corners, so the header has no words and
keeps the phones in the middle.
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import frame  # noqa: E402

BLUE, GLOW, SUB = frame.BLUE, frame.GLOW, frame.SUB


def backdrop(w, h):
    im = Image.new("RGB", (w, h), BLUE)
    glow = Image.new("L", (w, h), 0)
    ImageDraw.Draw(glow).ellipse((-w // 4, -h // 2, w + w // 4, h // 2), fill=90)
    im.paste(Image.new("RGB", (w, h), GLOW), (0, 0), glow.filter(ImageFilter.GaussianBlur(w // 18)))
    return im.convert("RGBA")


def put_phone(im, shot, x, top, width):
    p = frame.phone(shot, width=width)
    frame.shadow(im, (x, top + 40, x + p.width, top + 40 + p.height), round(width * 0.18), 110, 60)
    im.alpha_composite(p, (x, top))
    return p


def header(raws):
    w, h = 3840, 1646
    im = backdrop(w, h)
    names = ["4-viewer", "2-today", "5-favorites", "6-album", "1-welcome"]
    pw, gap = 640, 90
    total = len(names) * (pw + 52) + (len(names) - 1) * gap
    x = (w - total) // 2
    for i, n in enumerate(names):
        shot = Image.open(raws / f"{n}.png").convert("RGB")
        # The middle phone stands highest; the others step down toward the edges.
        top = 260 + abs(i - len(names) // 2) * 110
        put_phone(im, shot, x, top, pw)
        x += pw + 52 + gap
    return im.convert("RGB")


def search(raws, lang, head, sub):
    w, h = 3840, 2560
    im = backdrop(w, h)
    d = ImageDraw.Draw(im)
    rtl = lang in frame.RTL
    kw = {"direction": "rtl", "language": lang} if rtl else {}
    text_w = 1700
    size = 230
    hf = frame.font(lang, True, size)
    lines = frame.wrap(d, head, hf, text_w, kw)
    while len(lines) > 3 and size > 150:
        size -= 10
        hf = frame.font(lang, True, size)
        lines = frame.wrap(d, head, hf, text_w, kw)
    sf = frame.font(lang, False, 104)
    sublines = frame.wrap(d, sub, sf, text_w, kw)
    block = len(lines) * round(size * 1.12) + 70 + len(sublines) * 132
    y = (h - block) // 2
    # Words on the reading side, phones on the other.
    tx, anchor = (w - 320, "ra") if rtl else (320, "la")
    for line in lines:
        d.text((tx, y), line, font=hf, fill="white", anchor=anchor, **kw)
        y += round(size * 1.12)
    y += 70
    for line in sublines:
        d.text((tx, y), line, font=sf, fill=SUB, anchor=anchor, **kw)
        y += 132
    pw = 900
    back = Image.open(raws / "4-viewer.png").convert("RGB")
    front = Image.open(raws / "2-today.png").convert("RGB")
    if rtl:
        put_phone(im, back, 720, 330, pw)
        put_phone(im, front, 220, 560, pw)
    else:
        put_phone(im, back, w - 720 - pw - 52, 330, pw)
        put_phone(im, front, w - 220 - pw - 52, 560, pw)
    return im.convert("RGB")


def main():
    src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    for lang, (_, raws) in frame.LOCALES.items():
        if not (src / raws).is_dir():
            continue
        (out / lang).mkdir(parents=True, exist_ok=True)
        head, sub = frame.captions(lang)[0]
        header(src / raws).save(out / lang / "header.jpg", quality=92)
        search(src / raws, lang, head, sub).save(out / lang / "search-results.jpg", quality=92)
        print(out / lang)


if __name__ == "__main__":
    main()
