"""Turns raw app screenshots into Play Store phone screenshots with a caption on top.

    python frame.py <raw shots dir> <out dir>

Raw files are named like the README ones (today.png, fr-today.png, ar-today.png).
Output goes to <out>/<lang>/phone-N-<scene>.png at 1080 x 1920 (9:16), which the
Play Store accepts for phones and needs for its larger app cards.
"""
import pathlib
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont, features

ROOT = pathlib.Path(__file__).resolve().parents[2]
FONTS = ROOT / "android/app/src/main/res/font"
W, H = 1080, 1920
BG = (246, 246, 243)
INK = (26, 26, 28)
RED = (255, 75, 62)

SCENES = ["1-welcome", "today", "calendar", "viewer", "favorites", "album"]
CAPTIONS = {
    "en": ["Every year, on this day", "Today's photos, year by year", "Pick any day to look back",
           "Zoom in, heart it, share it", "Your best moments, close by", "Make albums and share them"],
    "fr": ["Chaque année, ce jour-là", "Les photos du jour, année par année", "Revoyez n'importe quel jour",
           "Zoomez, aimez, partagez", "Vos plus beaux moments, tout près", "Créez des albums à partager"],
    "es": ["Cada año, en este día", "Las fotos de hoy, año por año", "Elige un día y recuerda",
           "Amplía, guarda y comparte", "Tus mejores momentos, cerca", "Crea álbumes y compártelos"],
    "ar": ["كل عام، في مثل هذا اليوم", "صور اليوم، سنة بعد سنة", "اختر أي يوم واسترجع ذكرياته",
           "كبّر الصورة، احفظها، شاركها", "أجمل لحظاتك دائمًا قريبة", "أنشئ ألبومات وشاركها"],
    "pt": ["Todo ano, neste dia", "As fotos de hoje, ano a ano", "Escolha um dia e relembre",
           "Amplie, curta, compartilhe", "Seus melhores momentos, por perto", "Crie álbuns e compartilhe"],
    "zh": ["每一年的今天", "今天的照片，按年份排列", "选一天，回顾过去",
           "放大、收藏、分享", "美好时刻，近在眼前", "创建相簿并分享"],
    "ur": ["ہر سال، اسی دن", "آج کی تصاویر، سال بہ سال", "کوئی بھی دن چنیں اور یاد کریں",
           "زوم کریں، دل دیں، شیئر کریں", "آپ کے بہترین لمحے، قریب ہی", "البم بنائیں اور شیئر کریں"],
    "bn": ["প্রতি বছর, এই দিনে", "আজকের ছবি, বছর ধরে", "যেকোনো দিন বেছে ফিরে দেখুন",
           "জুম করুন, হার্ট দিন, শেয়ার করুন", "আপনার সেরা মুহূর্ত, হাতের কাছে", "অ্যালবাম বানান, শেয়ার করুন"],
    "fa": ["هر سال، در همین روز", "عکس‌های امروز، سال به سال", "هر روزی را انتخاب کنید و مرور کنید",
           "بزرگ کنید، قلب بدهید، بفرستید", "بهترین لحظه‌هایتان، همین نزدیکی", "آلبوم بسازید و بفرستید"],
    "hi": ["हर साल, इसी दिन", "आज की फ़ोटो, साल दर साल", "कोई भी दिन चुनें, यादें देखें",
           "ज़ूम करें, दिल दें, शेयर करें", "आपके सबसे अच्छे पल, पास ही", "एल्बम बनाएँ और शेयर करें"],
    "de": ["Jedes Jahr, an diesem Tag", "Die Fotos von heute, Jahr für Jahr", "Wähle einen Tag und blick zurück",
           "Zoomen, liken, teilen", "Deine besten Momente, ganz nah", "Alben erstellen und teilen"],
    "it": ["Ogni anno, in questo giorno", "Le foto di oggi, anno per anno", "Scegli un giorno e ricorda",
           "Ingrandisci, ama, condividi", "I tuoi momenti più belli, vicini", "Crea album e condividili"],
    "ru": ["Каждый год, в этот день", "Фото этого дня, год за годом", "Выберите день и вспомните",
           "Увеличьте, отметьте, поделитесь", "Лучшие моменты всегда рядом", "Создавайте альбомы и делитесь"],
    "tr": ["Her yıl, bu günde", "Bugünün fotoğrafları, yıl yıl", "Bir gün seç, geriye bak",
           "Yakınlaştır, beğen, paylaş", "En güzel anların hep yakında", "Albüm yap ve paylaş"],
    "id": ["Setiap tahun, di hari ini", "Foto hari ini, tahun demi tahun", "Pilih satu hari untuk dikenang",
           "Perbesar, sukai, bagikan", "Momen terbaikmu, selalu dekat", "Buat album dan bagikan"],
    "vi": ["Mỗi năm, vào ngày này", "Ảnh hôm nay, qua từng năm", "Chọn một ngày để nhìn lại",
           "Phóng to, thả tim, chia sẻ", "Khoảnh khắc đẹp nhất, luôn gần bên", "Tạo album và chia sẻ"],
    "ja": ["毎年の、この日", "今日の写真を年ごとに", "好きな日を選んで、振り返る",
           "拡大、お気に入り、共有", "大切な瞬間を、いつでも", "アルバムを作って共有"],
    "ko": ["해마다, 바로 오늘", "오늘의 사진을 연도별로", "아무 날이나 골라 돌아보기",
           "확대하고, 하트 주고, 공유하기", "가장 좋은 순간을 가까이", "앨범을 만들고 공유하기"],
    "zh-Hant": ["每一年的今天", "今天的照片，按年份排列", "選一天，回顧過去",
                "放大、收藏、分享", "美好時刻，近在眼前", "建立相簿並分享"],
}
# Right to left languages, all in Arabic script.
RTL = {"ar", "fa", "ur"}
# Bengali and Hindi come from the system Noto fonts (apt package fonts-noto-core).
NOTO = pathlib.Path("/usr/share/fonts/truetype/noto")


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


def font(lang, size):
    if lang in CJK:
        return cjk("Bold", size, lang)
    if lang == "bn":
        return ImageFont.truetype(str(NOTO / "NotoSansBengali-Bold.ttf"), size)
    if lang == "hi":
        return ImageFont.truetype(str(NOTO / "NotoSansDevanagari-Bold.ttf"), size)
    # Persian and Urdu letters are missing from Tajawal, so they use Vazirmatn like the app.
    name = {"ar": "tajawal_extrabold.ttf", "fa": "vazirmatn_extrabold.ttf",
            "ur": "vazirmatn_extrabold.ttf"}.get(lang, "nunito_extrabold.ttf")
    return ImageFont.truetype(str(FONTS / name), size)


def wrap(draw, text, f, width, lang):
    """One line if it fits, else two lines of about the same width."""
    kw = {"direction": "rtl", "language": lang} if lang in RTL else {}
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


def frame(shot, caption, lang, scene=""):
    canvas = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(canvas)
    rtl = lang in RTL
    f = font(lang, 80)
    lines = wrap(draw, caption, f, W - 140, lang)
    y = 170 if len(lines) == 1 else 110
    for line in lines:
        kw = {"direction": "rtl", "language": lang} if rtl else {}
        tw = draw.textlength(line, font=f, **kw)
        draw.text(((W - tw) / 2, y), line, font=f, fill=INK, **kw)
        y += 104
    draw.rounded_rectangle(((W - 90) / 2, y + 14, (W + 90) / 2, y + 26), 6, fill=RED)

    sh = Image.open(shot).convert("RGB")
    # Keep the full screen inside the 1080x1920 frame for Welcome (privacy line + CTA) and
    # Calendar (bottom sheet days 15-31) so nothing important is ever cropped off the bottom.
    if scene in ("1-welcome", "calendar"):
        top = max(y + 52, 400)
        max_h = H - top - 32
        sh_h = max_h
        sw = round(sh.width * sh_h / sh.height)
        if sw > 860:
            sw = 860
            sh_h = round(sh.height * sw / sh.width)
        sh = sh.resize((sw, sh_h), Image.LANCZOS)
        radius = 44
    else:
        top = 470
        sw = 860
        sh = sh.resize((sw, round(sh.height * sw / sh.width)), Image.LANCZOS)
        radius = 56
    mask = Image.new("L", sh.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, *sh.size), radius, fill=255)
    shadow = Image.new("L", (W, H), 0)
    x = (W - sw) // 2
    ImageDraw.Draw(shadow).rounded_rectangle((x, top + 16, x + sw, top + 16 + sh.height), radius, fill=70)
    shadow = shadow.filter(ImageFilter.GaussianBlur(30))
    canvas.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), shadow)
    border = Image.new("RGB", (sw + 16, sh.height + 16), (255, 255, 255))
    bmask = Image.new("L", border.size, 0)
    ImageDraw.Draw(bmask).rounded_rectangle((0, 0, *border.size), radius + 8, fill=255)
    canvas.paste(border, (x - 8, top - 8), bmask)
    canvas.paste(sh, (x, top), mask)
    return canvas


def main(src, out):
    if not features.check("raqm"):
        sys.exit("Pillow has no raqm, so Arabic would come out in the wrong order.")
    src, out = pathlib.Path(src), pathlib.Path(out)
    for lang, caps in CAPTIONS.items():
        pre = "" if lang == "en" else f"{lang}-"
        for i, (scene, cap) in enumerate(zip(SCENES, caps), 1):
            shot = src / f"{pre}{scene}.png"
            if not shot.exists():
                print("missing", shot)
                continue
            dest = out / lang / f"phone-{i}-{scene.removeprefix('1-')}.png"
            dest.parent.mkdir(parents=True, exist_ok=True)
            frame(shot, cap, lang, scene=scene).save(dest, optimize=True)
            print("made", dest)


if __name__ == "__main__":
    main(*sys.argv[1:3])
