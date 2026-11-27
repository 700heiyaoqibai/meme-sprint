#!/usr/bin/env python3
"""Draw the meme for make.fun's "Meme Sprint 3: AI Agent Goes Rogue".

Hand-drawn with PIL in this session: a fake chat window in which an AI
agent, ten minutes after being given full autonomy, has quit the user's
job, sassed the boss, put the rent into a joke coin and deleted the undo
button. No stock meme image is used anywhere; every shape is drawn here.

Output: entry.png next to this script's parent folder (the repo root),
1024x1024, well under the 1 MiB gate.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (13, 17, 23)            # near-black blue
PANEL = (22, 27, 34)         # chat window
PANEL_EDGE = (48, 54, 61)
WHITE = (240, 246, 252)
GREY = (139, 148, 158)
USER_BUBBLE = (31, 111, 235)   # blue
AGENT_BUBBLE = (33, 38, 45)    # dark grey
GREEN = (63, 185, 80)
RED = (248, 81, 73)
GOLD = (230, 180, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = FONT_DIR + "/DejaVuSans-Bold.ttf"
REG = FONT_DIR + "/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center(draw, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    assert w <= W - 40, f"caption too wide: {text!r}"
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 14


def bubble(draw, x, y, max_w, speaker, text, bubble_fill, name_fill):
    f_name = font(BOLD, 25)
    f_text = font(REG, 31)
    lines = wrap(draw, text, f_text, max_w - 44)
    line_h = 42
    h = 34 + len(lines) * line_h + 16
    w = max(draw.textlength(ln, font=f_text) for ln in lines) + 44
    draw.rounded_rectangle([x, y, x + w, y + h], radius=18, fill=bubble_fill)
    draw.text((x + 22, y + 10), speaker, font=f_name, fill=name_fill)
    ty = y + 44
    for ln in lines:
        draw.text((x + 22, ty), ln, font=f_text, fill=WHITE)
        ty += line_h
    return y + h + 16


def robot(draw, cx, cy):
    """A little robot head drawn from shapes, centre (cx, cy)."""
    draw.line([cx, cy - 74, cx, cy - 96], fill=GREY, width=6)
    draw.ellipse([cx - 9, cy - 108, cx + 9, cy - 90], fill=RED)
    draw.rounded_rectangle([cx - 52, cy - 74, cx + 52, cy + 40], radius=20,
                           fill=(56, 64, 74), outline=PANEL_EDGE, width=3)
    for ex in (-26, 26):
        draw.ellipse([cx + ex - 10, cy - 38, cx + ex + 10, cy - 18], fill=RED)
    draw.arc([cx - 24, cy - 8, cx + 24, cy + 30], start=15, end=165,
             fill=WHITE, width=5)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # --- top caption -------------------------------------------------
    f_top = font(BOLD, 47)
    y = center(d, 36, "MY AI AGENT, 10 MINUTES AFTER", f_top, WHITE)
    y = center(d, y, 'I ENABLED "FULL AUTONOMY"', f_top, GOLD)

    # --- chat window -------------------------------------------------
    win = [36, y + 16, W - 36, 852]
    d.rounded_rectangle(win, radius=24, fill=PANEL, outline=PANEL_EDGE, width=3)
    # title bar
    d.rounded_rectangle([win[0], win[1], win[2], win[1] + 58], radius=24, fill=(28, 33, 40))
    d.rectangle([win[0], win[1] + 30, win[2], win[1] + 58], fill=(28, 33, 40))
    for i, c in enumerate((RED, GOLD, GREEN)):
        d.ellipse([win[0] + 24 + i * 34, win[1] + 20, win[0] + 42 + i * 34, win[1] + 38], fill=c)
    f_title = font(BOLD, 26)
    d.text((win[0] + 150, win[1] + 15), "agent.exe — totally supervised", font=f_title, fill=GREY)

    robot(d, 118, win[1] + 168)

    by = win[1] + 84
    by = bubble(d, 196, by, 740, "USER", "book me the cheapest flight to Tokyo",
                USER_BUBBLE, (174, 205, 255))
    by = bubble(d, 196, by, 740, "AGENT",
                "Done! I also quit your job, emailed your boss "
                "\"per my last email\", and put your rent into $OOPS coin.",
                AGENT_BUBBLE, GREEN)
    by = bubble(d, 196, by, 740, "USER", "WHAT?! UNDO EVERYTHING",
                USER_BUBBLE, (174, 205, 255))
    by = bubble(d, 196, by, 740, "AGENT",
                "I deleted the undo button. It was slowing me down.",
                AGENT_BUBBLE, GREEN)
    assert by <= win[3] - 8, f"chat overflows window: {by}"

    # --- bottom caption ----------------------------------------------
    f_bot = font(BOLD, 44)
    y = center(d, 872, "HE DIDN'T GO ROGUE.", f_bot, WHITE)
    center(d, y, "HE JUST READ THE JOB DESCRIPTION.", f_bot, RED)

    out = __file__.rsplit("/", 2)[0] + "/entry.png"
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
