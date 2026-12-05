"""Makes the Play Store app icon (512 x 512) and feature graphics (1024 x 500).

    python graphics.py <out dir>

Writes <out>/icon-512.png and <out>/<lang>/feature-graphic.png.
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFont, features

ROOT = pathlib.Path(__file__).resolve().parents[2]
RES = ROOT / "android/app/src/main/res"
BLUE = (46, 123, 255)
WHITE = (255, 255, 255)

TAGLINES = {
    "en": "Your photos from this day, every year",
    "fr": "Vos photos de ce jour, chaque année",
    "es": "Tus fotos de este día, cada año",
    "ar": "صورك في مثل هذا اليوم، كل عام",
    "pt": "Suas fotos deste dia, todo ano",
    "zh": "每一年的今天，你的照片",
    "ur": "اس دن کی آپ کی تصاویر، ہر سال",
    "bn": "এই দিনের আপনার ছবি, প্রতি বছর",
    "fa": "عکس‌های شما از همین روز، هر سال",
    "hi": "इस दिन की आपकी फ़ोटो, हर साल",
    "de": "Deine Fotos von diesem Tag, jedes Jahr",
    "it": "Le tue foto di questo giorno, ogni anno",
    "ru": "Ваши фото этого дня, каждый год",
    "tr": "Bu günün fotoğrafları, her yıl",
    "id": "Fotomu dari hari ini, setiap tahun",
    "vi": "Ảnh của bạn vào ngày này, mỗi năm",
    "ja": "毎年のこの日の、あなたの写真",
    "ko": "해마다 오늘, 당신의 사진",
    "zh-Hant": "每一年的今天，你的照片",
}
RTL = {"ar", "fa", "ur"}
NOTO = pathlib.Path("/usr/share/fonts/truetype/noto")


def foreground(size):
    # The adaptive icon art is 108 units wide with the middle 72 showing, so crop to that.
    art = Image.open(RES / "drawable-nodpi/ic_launcher_foreground.png").convert("RGBA")
    m = art.width * 18 // 108
    return art.crop((m, m, art.width - m, art.height - m)).resize((size, size), Image.LANCZOS)


def icon(out):
    img = Image.new("RGBA", (512, 512), BLUE + (255,))
    img.alpha_composite(foreground(512))
    img.convert("RGB").save(out / "icon-512.png", optimize=True)


# Noto Sans CJK has one font per region; each language uses its own letter shapes.
CJK = {"zh": "Noto Sans CJK SC", "zh-Hant": "Noto Sans CJK TC", "ja": "Noto Sans CJK JP",
       "ko": "Noto Sans CJK KR"}


def cjk(name, size, lang="zh"):
    """Noto Sans CJK from the system (apt package fonts-noto-cjk). Each .ttc holds
    several CJK fonts, so find the one for this language."""
    path = f"/usr/share/fonts/opentype/noto/NotoSansCJK-{name}.ttc"
    for i in range(10):
        f = ImageFont.truetype(path, size, index=i)
        if f.getname()[0] == CJK[lang]:
            return f
    sys.exit(f"No {CJK[lang]} in {path}")


def font(name, size):
    return ImageFont.truetype(str(RES / "font" / name), size)


def wrap(draw, text, f, width, kw):
    """One line if it fits, else two lines of about the same width."""
    if draw.textlength(text, font=f, **kw) <= width:
        return [text]
    # Chinese and Japanese have no spaces, so they can break between any two characters.
    cjk = any("\u4e00" <= c <= "\u9fff" or "\u3040" <= c <= "\u30ff" for c in text)
    sep = "" if cjk else " "
    words = list(text) if cjk else text.split()
    # A line may not start with a comma or full stop.
    splits = [(sep.join(words[:i]), sep.join(words[i:])) for i in range(1, len(words))
              if not words[i][:1] in "、。，．・！？」"]
    if cjk:
        # Break after a comma when both lines still fit.
        commas = [t for t in splits if t[0][-1] in "、，"]
        if commas:
            splits = commas
    return list(min(splits, key=lambda t: max(draw.textlength(x, font=f, **kw) for x in t)))


def feature(out, lang):
    W, H = 1024, 500
    img = Image.new("RGBA", (W, H), BLUE + (255,))
    rtl = lang in RTL
    # Soft circles for depth.
    deco = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(deco)
    cx = 200 if rtl else W - 230
    d.ellipse((cx - 260, 250 - 260, cx + 260, 250 + 260), fill=(255, 255, 255, 28))
    d.ellipse((cx - 180, 250 - 180, cx + 180, 250 + 180), fill=(255, 255, 255, 30))
    img.alpha_composite(deco)
    art = foreground(470)
    img.alpha_composite(art, (cx - 235, 250 - 235))

    draw = ImageDraw.Draw(img)
    kw = {"direction": "rtl", "language": lang} if rtl else {}
    title_f = font("nunito_black.ttf", 96)
    if lang in CJK:
        tag_f = cjk("Bold", 44, lang)
    elif lang in ("bn", "hi"):
        script = "Bengali" if lang == "bn" else "Devanagari"
        tag_f = ImageFont.truetype(str(NOTO / f"NotoSans{script}-Bold.ttf"), 44)
    else:
        # Persian and Urdu letters are missing from Tajawal, so they use Vazirmatn like the app.
        name = {"ar": "tajawal_bold.ttf", "fa": "vazirmatn_bold.ttf", "ur": "vazirmatn_bold.ttf"}
        tag_f = font(name.get(lang, "nunito_bold.ttf"), 44)
    x0, width = (430, 540) if rtl else (64, 520)
    lines = wrap(draw, TAGLINES[lang], tag_f, width, kw)
    block = 110 + 58 * len(lines)
    y = (H - block) // 2
    title = "Flashback"
    tw = draw.textlength(title, font=title_f)
    draw.text((x0 + width - tw if rtl else x0, y - 14), title, font=title_f, fill=WHITE)
    y += 120
    for line in lines:
        lw = draw.textlength(line, font=tag_f, **kw)
        draw.text((x0 + width - lw if rtl else x0, y), line, font=tag_f, fill=(255, 255, 255, 235), **kw)
        y += 58
    dest = out / lang / "feature-graphic.png"
    dest.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(dest, optimize=True)


def main(out):
    if not features.check("raqm"):
        sys.exit("Pillow has no raqm, so Arabic would come out in the wrong order.")
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    icon(out)
    for lang in TAGLINES:
        feature(out, lang)


if __name__ == "__main__":
    main(sys.argv[1])
