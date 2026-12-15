"""Põe um print de tela dentro de uma janela de terminal (barra + borda verde-escura).

Uso: python scripts/frame_screens.py <print.png> <caminho na barra> <saida.jpg>
Ex.: python scripts/frame_screens.py moven.png "~/produtos/moven" assets/screen-moven.jpg

Precisa de Pillow (pip install pillow) e, de preferência, da fonte JetBrains Mono.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

BG = (5, 8, 6)
PANEL = (10, 17, 12)
LINE = (31, 58, 36)
MUTED = (138, 162, 135)
PHOSPHOR = (167, 239, 158)

W = 1200          # largura final da imagem
PAD = 10          # respiro entre a borda e o print
BAR = 46          # altura da barra de título


def font(size: int) -> ImageFont.ImageFont:
    for path in [
        "/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Regular.ttf",
        "C:/Windows/Fonts/consola.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ]:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def frame(src: str, title: str, out: str) -> None:
    shot = Image.open(src).convert("RGB")
    inner_w = W - 2 * PAD - 2
    shot = shot.resize((inner_w, round(shot.height * inner_w / shot.width)), Image.LANCZOS)
    H = 1 + BAR + PAD + shot.height + PAD + 1

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], fill=PANEL, outline=LINE)
    d.line([1, BAR, W - 2, BAR], fill=LINE)
    for i in range(3):  # os três "botões" da janela, só contorno, como no site
        x = 22 + i * 22
        d.ellipse([x, BAR / 2 - 6, x + 12, BAR / 2 + 6], outline=LINE, width=2)
    f = font(17)
    d.text((100, BAR / 2), title, font=f, fill=MUTED, anchor="lm")
    # cursor piscando "congelado" no fim do caminho
    tx = 100 + d.textlength(title, font=f) + 8
    d.rectangle([tx, BAR / 2 - 9, tx + 9, BAR / 2 + 9], fill=PHOSPHOR)

    img.paste(shot, (1 + PAD, BAR + 1 + PAD))
    img.save(out, quality=86, optimize=True, progressive=True)
    print(f"{out}: {img.width}x{img.height}")


if __name__ == "__main__":
    frame(*sys.argv[1:4])
