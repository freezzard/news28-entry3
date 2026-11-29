# Paint entry 3 news-image-20261128 — "THE WORLD IN ONE DAY" digest 36 cerita.
# Deterministik: Pillow saja, tanpa network, tanpa jam, tanpa random.
# Kanvas 1024x1024 RGB. Semua teks tubuh >= 11 px (resep Digest Final-Heat Proof).
# Anggaran vertikal: strip 26, masthead 30-92, subhead 96, angka 122-166,
# tally 176, UTC 198-220, hero 226-396 (170), row1 404-556 (152),
# row2 564-716 (152), peta 724-796 (72), ALSO 804-952, DATE CHECK 958-996,
# footer 1002-1022. Kartu: scene 60/50, region 12, headline maks 2 baris,
# tubuh 11 px maks 2 baris, sumber di dasar kartu. Peta digambar fraksional
# di dalam kotaknya. Baris panjang diukur agar muat dalam 1024 px.

from PIL import Image, ImageDraw, ImageFont

NEWS28C_W = 1024
NEWS28C_H = 1024
NEWS28C_PAPER = (247, 242, 231)
NEWS28C_INK = (17, 17, 17)
NEWS28C_NAVY = (13, 27, 62)
NEWS28C_RED = (176, 30, 36)
NEWS28C_GOLD = (201, 162, 39)
NEWS28C_BLUE = (31, 90, 150)
NEWS28C_GREEN = (39, 120, 70)
NEWS28C_TEAL = (14, 110, 110)
NEWS28C_ORANGE = (214, 110, 20)
NEWS28C_PURPLE = (110, 70, 150)
NEWS28C_BROWN = (140, 90, 40)
NEWS28C_GREY = (90, 90, 90)
NEWS28C_LINE = (120, 110, 95)
NEWS28C_CARD = (255, 253, 247)
NEWS28C_SCENE_SKY = (186, 214, 232)
NEWS28C_SCENE_NIGHT = (18, 28, 58)

NEWS28C_DEJAVU = "/usr/share/fonts/truetype/dejavu/"


def news28c_font(news28c_path, news28c_size):
    news28c_loaded = ImageFont.truetype(news28c_path, news28c_size)
    return news28c_loaded


def news28c_serif(news28c_size):
    news28c_result = news28c_font(NEWS28C_DEJAVU + "DejaVuSerif-Bold.ttf", news28c_size)
    return news28c_result


def news28c_serif_plain(news28c_size):
    news28c_result = news28c_font(NEWS28C_DEJAVU + "DejaVuSerif.ttf", news28c_size)
    return news28c_result


def news28c_sans(news28c_size, news28c_bold):
    news28c_picked = "DejaVuSans.ttf"
    if news28c_bold:
        news28c_picked = "DejaVuSans-Bold.ttf"
    news28c_result = news28c_font(NEWS28C_DEJAVU + news28c_picked, news28c_size)
    return news28c_result


def news28c_wrap(news28c_draw, news28c_text, news28c_font_obj, news28c_max_w):
    news28c_words = news28c_text.split(" ")
    news28c_lines = []
    news28c_current = ""
    news28c_idx = 0
    news28c_total = len(news28c_words)
    news28c_running = news28c_idx < news28c_total
    while news28c_running:
        news28c_word = news28c_words[news28c_idx]
        news28c_has = len(news28c_current) > 0
        news28c_candidate = news28c_word
        if news28c_has:
            news28c_candidate = news28c_current + " " + news28c_word
        news28c_wide = news28c_draw.textlength(news28c_candidate, font=news28c_font_obj)
        news28c_fits = news28c_wide <= news28c_max_w
        if news28c_fits:
            news28c_current = news28c_candidate
        news28c_overflow = (news28c_fits is False) and news28c_has
        if news28c_overflow:
            news28c_lines = news28c_lines + [news28c_current]
            news28c_current = news28c_word
        news28c_lost = (news28c_fits is False) and (news28c_has is False)
        if news28c_lost:
            news28c_current = news28c_word
        news28c_idx = news28c_idx + 1
        news28c_running = news28c_idx < news28c_total
    news28c_tail = len(news28c_current) > 0
    news28c_result_lines = news28c_lines
    if news28c_tail:
        news28c_result_lines = news28c_lines + [news28c_current]
    return news28c_result_lines


def news28c_text_block(news28c_draw, news28c_x, news28c_y, news28c_text, news28c_font_obj, news28c_max_w, news28c_leading, news28c_fill, news28c_max_lines):
    news28c_lines = news28c_wrap(news28c_draw, news28c_text, news28c_font_obj, news28c_max_w)
    news28c_capped = news28c_lines[:news28c_max_lines]
    news28c_row = 0
    news28c_count = len(news28c_capped)
    news28c_go = news28c_row < news28c_count
    while news28c_go:
        news28c_line = news28c_capped[news28c_row]
        news28c_yy = news28c_y + news28c_row * news28c_leading
        news28c_draw.text((news28c_x, news28c_yy), news28c_line, font=news28c_font_obj, fill=news28c_fill)
        news28c_row = news28c_row + 1
        news28c_go = news28c_row < news28c_count
    news28c_used = news28c_y + news28c_count * news28c_leading
    return news28c_used


def news28c_pill(news28c_draw, news28c_x, news28c_y, news28c_text, news28c_font_obj, news28c_bg, news28c_fg):
    news28c_w = int(news28c_draw.textlength(news28c_text, font=news28c_font_obj)) + 12
    news28c_h = 16
    news28c_draw.rounded_rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], radius=8, fill=news28c_bg)
    news28c_draw.text((news28c_x + 6, news28c_y + 2), news28c_text, font=news28c_font_obj, fill=news28c_fg)
    return news28c_w


def news28c_number_badge(news28c_draw, news28c_x, news28c_y, news28c_num):
    news28c_r = 11
    news28c_cx = news28c_x + news28c_r
    news28c_cy = news28c_y + news28c_r
    news28c_draw.ellipse([news28c_cx - news28c_r, news28c_cy - news28c_r, news28c_cx + news28c_r, news28c_cy + news28c_r], fill=NEWS28C_NAVY, outline=(255, 255, 255), width=2)
    news28c_label = str(news28c_num)
    news28c_font_obj = news28c_sans(11, True)
    news28c_tw = news28c_draw.textlength(news28c_label, font=news28c_font_obj)
    news28c_draw.text((news28c_cx - news28c_tw / 2, news28c_cy - 8), news28c_label, font=news28c_font_obj, fill=(255, 255, 255))


def news28c_skyline(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h, news28c_color):
    news28c_heights = [0.45, 0.7, 0.55, 0.85, 0.6, 0.75, 0.5]
    news28c_n = len(news28c_heights)
    news28c_bw = news28c_w / news28c_n
    news28c_i = 0
    news28c_go = news28c_i < news28c_n
    while news28c_go:
        news28c_bh = news28c_h * news28c_heights[news28c_i]
        news28c_bx = news28c_x + news28c_i * news28c_bw
        news28c_draw.rectangle([news28c_bx + 1, news28c_y + news28c_h - news28c_bh, news28c_bx + news28c_bw - 1, news28c_y + news28c_h], fill=news28c_color)
        news28c_i = news28c_i + 1
        news28c_go = news28c_i < news28c_n


def news28c_scene_taiwan(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=NEWS28C_SCENE_SKY)
    news28c_draw.ellipse([news28c_x + news28c_w - 52, news28c_y + 6, news28c_x + news28c_w - 18, news28c_y + 40], fill=(250, 220, 120))
    news28c_draw.polygon([(news28c_x, news28c_y + news28c_h), (news28c_x + 70, news28c_y + 18), (news28c_x + 150, news28c_y + news28c_h)], fill=(150, 180, 140))
    news28c_draw.polygon([(news28c_x + 90, news28c_y + news28c_h), (news28c_x + 190, news28c_y + 30), (news28c_x + 280, news28c_y + news28c_h)], fill=(130, 165, 125))
    news28c_cx = news28c_x + 52
    news28c_base = news28c_y + news28c_h
    news28c_draw.polygon([(news28c_cx - 16, news28c_base), (news28c_cx - 9, news28c_y + 8), (news28c_cx + 9, news28c_y + 8), (news28c_cx + 16, news28c_base)], fill=(90, 110, 130))
    news28c_draw.rectangle([news28c_cx - 20, news28c_base - 12, news28c_cx + 20, news28c_base], fill=(70, 90, 110))
    news28c_bx = news28c_x + news28c_w - 92
    news28c_by = news28c_y + news28c_h - 34
    news28c_draw.rectangle([news28c_bx, news28c_by, news28c_bx + 62, news28c_by + 30], fill=NEWS28C_RED)
    news28c_draw.rectangle([news28c_bx + 8, news28c_by - 10, news28c_bx + 54, news28c_by], fill=(60, 60, 60))
    news28c_font_obj = news28c_sans(13, True)
    news28c_draw.text((news28c_bx + 14, news28c_by + 8), "VOTE", font=news28c_font_obj, fill=(255, 255, 255))


def news28c_scene_kunar(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(232, 214, 180))
    news28c_draw.polygon([(news28c_x, news28c_y + news28c_h), (news28c_x + 80, news28c_y + 20), (news28c_x + 170, news28c_y + news28c_h)], fill=(170, 140, 110))
    news28c_sx = news28c_x + 30
    news28c_sy = news28c_y + news28c_h - 44
    news28c_draw.rectangle([news28c_sx, news28c_sy, news28c_sx + 120, news28c_sy + 40], fill=(240, 235, 220))
    news28c_draw.polygon([(news28c_sx - 6, news28c_sy), (news28c_sx + 60, news28c_sy - 22), (news28c_sx + 126, news28c_sy)], fill=NEWS28C_RED)
    news28c_draw.rectangle([news28c_sx + 52, news28c_sy + 18, news28c_sx + 68, news28c_sy + 40], fill=(90, 70, 50))
    news28c_font_obj = news28c_sans(10, True)
    news28c_draw.text((news28c_sx + 42, news28c_sy - 20), "SCHOOL", font=news28c_font_obj, fill=NEWS28C_INK)
    news28c_ax = news28c_x + news28c_w - 92
    news28c_ay = news28c_y + news28c_h - 30
    news28c_draw.rectangle([news28c_ax, news28c_ay, news28c_ax + 78, news28c_ay + 22], fill=(255, 255, 255), outline=NEWS28C_RED, width=2)
    news28c_draw.rectangle([news28c_ax + 30, news28c_ay + 5, news28c_ax + 48, news28c_ay + 17], fill=NEWS28C_RED)
    news28c_draw.ellipse([news28c_ax + 14, news28c_ay + 18, news28c_ax + 24, news28c_ay + 26], fill=NEWS28C_INK)
    news28c_draw.ellipse([news28c_ax + 56, news28c_ay + 18, news28c_ax + 66, news28c_ay + 26], fill=NEWS28C_INK)
    news28c_draw.ellipse([news28c_x + news28c_w - 70, news28c_y + 4, news28c_x + news28c_w - 34, news28c_y + 26], fill=(120, 120, 120))
    news28c_draw.ellipse([news28c_x + news28c_w - 88, news28c_y + 14, news28c_x + news28c_w - 58, news28c_y + 34], fill=(140, 140, 140))


def news28c_scene_drones(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=NEWS28C_SCENE_NIGHT)
    news28c_skyline(news28c_draw, news28c_x, news28c_y + news28c_h - 34, news28c_w, 34, (40, 48, 80))
    news28c_ex = news28c_x + int(news28c_w * 0.62)
    news28c_ey = news28c_y + news28c_h - 44
    news28c_draw.polygon([(news28c_ex, news28c_ey - 22), (news28c_ex + 14, news28c_ey), (news28c_ex, news28c_ey + 6), (news28c_ex - 14, news28c_ey)], fill=(255, 150, 40))
    news28c_draw.polygon([(news28c_ex - 8, news28c_ey - 10), (news28c_ex + 8, news28c_ey - 10), (news28c_ex, news28c_ey + 2)], fill=(255, 200, 80))
    news28c_drones = [(0.15, 0.18), (0.35, 0.1), (0.55, 0.22), (0.8, 0.12), (0.9, 0.3)]
    news28c_i = 0
    news28c_go = news28c_i < len(news28c_drones)
    while news28c_go:
        news28c_fx = news28c_x + int(news28c_w * news28c_drones[news28c_i][0])
        news28c_fy = news28c_y + int(news28c_h * news28c_drones[news28c_i][1])
        news28c_draw.line([news28c_fx - 8, news28c_fy, news28c_fx + 8, news28c_fy], fill=(255, 255, 255), width=2)
        news28c_draw.line([news28c_fx, news28c_fy - 3, news28c_fx, news28c_fy + 3], fill=(255, 255, 255), width=2)
        news28c_i = news28c_i + 1
        news28c_go = news28c_i < len(news28c_drones)
    news28c_stars = [(0.08, 0.08), (0.45, 0.06), (0.7, 0.05), (0.25, 0.3), (0.95, 0.08)]
    news28c_j = 0
    news28c_go2 = news28c_j < len(news28c_stars)
    while news28c_go2:
        news28c_sx2 = news28c_x + int(news28c_w * news28c_stars[news28c_j][0])
        news28c_sy2 = news28c_y + int(news28c_h * news28c_stars[news28c_j][1])
        news28c_draw.ellipse([news28c_sx2, news28c_sy2, news28c_sx2 + 3, news28c_sy2 + 3], fill=(255, 255, 200))
        news28c_j = news28c_j + 1
        news28c_go2 = news28c_j < len(news28c_stars)


def news28c_scene_victoria(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(214, 226, 238))
    news28c_bx = news28c_x + 30
    news28c_by = news28c_y + news28c_h - 46
    news28c_draw.rectangle([news28c_bx, news28c_by, news28c_bx + 130, news28c_by + 42], fill=(235, 230, 215))
    news28c_draw.polygon([(news28c_bx - 8, news28c_by), (news28c_bx + 65, news28c_by - 20), (news28c_bx + 138, news28c_by)], fill=(90, 90, 90))
    news28c_c = 0
    news28c_go = news28c_c < 5
    while news28c_go:
        news28c_cx = news28c_bx + 16 + news28c_c * 24
        news28c_draw.rectangle([news28c_cx, news28c_by + 6, news28c_cx + 8, news28c_by + 42], fill=(160, 150, 130))
        news28c_c = news28c_c + 1
        news28c_go = news28c_c < 5
    news28c_draw.ellipse([news28c_x + news28c_w - 52, news28c_y + 8, news28c_x + news28c_w - 12, news28c_y + 48], fill=NEWS28C_GREEN)
    news28c_font_obj = news28c_sans(20, True)
    news28c_draw.text((news28c_x + news28c_w - 42, news28c_y + 14), "✓", font=news28c_font_obj, fill=(255, 255, 255))


def news28c_scene_myanmar(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(220, 232, 200))
    news28c_draw.polygon([(news28c_x, news28c_y + news28c_h), (news28c_x + 60, news28c_y + 26), (news28c_x + 130, news28c_y + news28c_h)], fill=(150, 170, 110))
    news28c_hx = news28c_x + 24
    news28c_hy = news28c_y + news28c_h - 34
    news28c_draw.rectangle([news28c_hx, news28c_hy, news28c_hx + 56, news28c_hy + 30], fill=(200, 170, 120))
    news28c_draw.polygon([(news28c_hx - 4, news28c_hy), (news28c_hx + 28, news28c_hy - 16), (news28c_hx + 60, news28c_hy)], fill=(140, 90, 50))
    news28c_hx2 = news28c_x + news28c_w - 92
    news28c_draw.rectangle([news28c_hx2, news28c_hy, news28c_hx2 + 56, news28c_hy + 30], fill=(190, 160, 110))
    news28c_draw.polygon([(news28c_hx2 - 4, news28c_hy), (news28c_hx2 + 28, news28c_hy - 16), (news28c_hx2 + 60, news28c_hy)], fill=(140, 90, 50))
    news28c_px = news28c_x + int(news28c_w * 0.55)
    news28c_py = news28c_y + 12
    news28c_draw.polygon([(news28c_px, news28c_py), (news28c_px + 34, news28c_py + 6), (news28c_px + 8, news28c_py + 12)], fill=(90, 90, 90))
    news28c_draw.ellipse([news28c_x + news28c_w - 46, news28c_y + 6, news28c_x + news28c_w - 16, news28c_y + 30], fill=(120, 120, 120))


def news28c_scene_netanyahu(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(228, 222, 210))
    news28c_draw.rectangle([news28c_x + 16, news28c_y + 12, news28c_x + news28c_w - 16, news28c_y + 34], fill=(255, 255, 255), outline=NEWS28C_BLUE, width=2)
    news28c_draw.line([news28c_x + 16, news28c_y + 18, news28c_x + news28c_w - 16, news28c_y + 18], fill=NEWS28C_BLUE, width=2)
    news28c_draw.line([news28c_x + 16, news28c_y + 28, news28c_x + news28c_w - 16, news28c_y + 28], fill=NEWS28C_BLUE, width=2)
    news28c_draw.polygon([(news28c_x + 60, news28c_y + 16), (news28c_x + 66, news28c_y + 23), (news28c_x + 60, news28c_y + 30), (news28c_x + 54, news28c_y + 23)], fill=NEWS28C_BLUE)
    news28c_p1x = news28c_x + 40
    news28c_p1y = news28c_y + news28c_h - 30
    news28c_draw.ellipse([news28c_p1x, news28c_p1y - 14, news28c_p1x + 16, news28c_p1y + 2], fill=(220, 180, 140))
    news28c_draw.rectangle([news28c_p1x - 2, news28c_p1y + 2, news28c_p1x + 18, news28c_y + news28c_h], fill=(40, 60, 110))
    news28c_p2x = news28c_x + news28c_w - 60
    news28c_draw.ellipse([news28c_p2x, news28c_p1y - 14, news28c_p2x + 16, news28c_p1y + 2], fill=(220, 180, 140))
    news28c_draw.rectangle([news28c_p2x - 2, news28c_p1y + 2, news28c_p2x + 18, news28c_y + news28c_h], fill=(90, 90, 90))
    news28c_draw.ellipse([news28c_x + int(news28c_w / 2) - 8, news28c_p1y - 6, news28c_x + int(news28c_w / 2) + 8, news28c_p1y + 10], fill=NEWS28C_GOLD)


def news28c_scene_quake(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(200, 210, 225))
    news28c_skyline(news28c_draw, news28c_x + 8, news28c_y + news28c_h - 40, news28c_w - 16, 40, (110, 120, 140))
    news28c_cx = news28c_x + 20
    news28c_cy = news28c_y + news28c_h - 8
    news28c_draw.line([news28c_cx, news28c_cy, news28c_cx + 40, news28c_cy - 30, news28c_cx + 70, news28c_cy - 6, news28c_cx + 110, news28c_cy - 34, news28c_cx + 150, news28c_cy - 10], fill=NEWS28C_RED, width=3)
    news28c_draw.line([news28c_x + 10, news28c_y + 10, news28c_x + news28c_w - 10, news28c_y + 10], fill=NEWS28C_RED, width=2)
    news28c_draw.line([news28c_x + 10, news28c_y + 16, news28c_x + news28c_w - 10, news28c_y + 16], fill=(255, 255, 255), width=1)
    news28c_draw.line([news28c_x + 30, news28c_y + 10, news28c_x + 44, news28c_y + 26, news28c_x + 58, news28c_y + 10, news28c_x + 78, news28c_y + 26], fill=NEWS28C_RED, width=2)


def news28c_scene_macys(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(190, 215, 235))
    news28c_skyline(news28c_draw, news28c_x, news28c_y + news28c_h - 36, news28c_w, 36, (100, 110, 135))
    news28c_draw.ellipse([news28c_x + 30, news28c_y + 6, news28c_x + 78, news28c_y + 34], fill=(255, 120, 120), outline=NEWS28C_RED, width=2)
    news28c_draw.ellipse([news28c_x + news28c_w - 78, news28c_y + 10, news28c_x + news28c_w - 34, news28c_y + 34], fill=(120, 180, 255), outline=NEWS28C_BLUE, width=2)
    news28c_draw.ellipse([news28c_x + int(news28c_w / 2) - 18, news28c_y + 2, news28c_x + int(news28c_w / 2) + 18, news28c_y + 26], fill=NEWS28C_GOLD)
    news28c_dots = [(0.1, 0.6), (0.25, 0.55), (0.75, 0.6), (0.9, 0.55), (0.5, 0.62)]
    news28c_i = 0
    news28c_go = news28c_i < len(news28c_dots)
    while news28c_go:
        news28c_dx = news28c_x + int(news28c_w * news28c_dots[news28c_i][0])
        news28c_dy = news28c_y + int(news28c_h * news28c_dots[news28c_i][1])
        news28c_draw.ellipse([news28c_dx, news28c_dy, news28c_dx + 5, news28c_dy + 5], fill=NEWS28C_RED)
        news28c_i = news28c_i + 1
        news28c_go = news28c_i < len(news28c_dots)


def news28c_scene_falklands(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(170, 205, 230))
    news28c_draw.rectangle([news28c_x, news28c_y + news28c_h - 22, news28c_x + news28c_w, news28c_y + news28c_h], fill=(40, 90, 140))
    news28c_wx = news28c_x + int(news28c_w * 0.4)
    news28c_wy = news28c_y + 12
    news28c_draw.rectangle([news28c_wx, news28c_wy + 18, news28c_wx + 10, news28c_wy + 44], fill=(80, 80, 80))
    news28c_draw.rectangle([news28c_wx - 22, news28c_wy, news28c_wx + 32, news28c_wy + 18], fill=(60, 60, 60))
    news28c_draw.line([news28c_wx - 30, news28c_wy + 44, news28c_wx + 40, news28c_wy + 44], fill=(60, 60, 60), width=3)
    news28c_draw.polygon([(news28c_wx + 14, news28c_wy - 8), (news28c_wx + 26, news28c_wy + 4), (news28c_wx + 14, news28c_wy + 8)], fill=NEWS28C_RED)
    news28c_draw.arc([news28c_x + 12, news28c_y + news28c_h - 18, news28c_x + 60, news28c_y + news28c_h + 2], 180, 360, fill=(255, 255, 255), width=2)
    news28c_draw.arc([news28c_x + news28c_w - 60, news28c_y + news28c_h - 18, news28c_x + news28c_w - 12, news28c_y + news28c_h + 2], 180, 360, fill=(255, 255, 255), width=2)


def news28c_scene_funeral(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(215, 225, 200))
    news28c_draw.ellipse([news28c_x + news28c_w - 50, news28c_y + 6, news28c_x + news28c_w - 16, news28c_y + 40], fill=NEWS28C_GOLD)
    news28c_draw.polygon([(news28c_x, news28c_y + news28c_h), (news28c_x + 80, news28c_y + 30), (news28c_x + 170, news28c_y + news28c_h)], fill=(140, 165, 110))
    news28c_fx = news28c_x + 24
    news28c_fy = news28c_y + 12
    news28c_draw.rectangle([news28c_fx, news28c_fy, news28c_fx + 84, news28c_fy + 44], fill=(255, 255, 255), outline=(150, 150, 150), width=1)
    news28c_draw.polygon([(news28c_fx, news28c_fy), (news28c_fx + 84, news28c_fy), (news28c_fx + 84, news28c_fy + 12), (news28c_fx, news28c_fy + 12)], fill=NEWS28C_RED)
    news28c_draw.polygon([(news28c_fx, news28c_fy + 32), (news28c_fx + 84, news28c_fy + 32), (news28c_fx + 84, news28c_fy + 44), (news28c_fx, news28c_fy + 44)], fill=NEWS28C_BLUE)
    news28c_draw.polygon([(news28c_fx, news28c_fy + 12), (news28c_fx + 34, news28c_fy + 22), (news28c_fx, news28c_fy + 32)], fill=NEWS28C_GREEN)
    news28c_draw.polygon([(news28c_fx + 84, news28c_fy + 12), (news28c_fx + 50, news28c_fy + 22), (news28c_fx + 84, news28c_fy + 32)], fill=(255, 200, 40))


def news28c_scene_crete(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(175, 210, 235))
    news28c_draw.rectangle([news28c_x, news28c_y + news28c_h - 30, news28c_x + news28c_w, news28c_y + news28c_h], fill=(50, 110, 160))
    news28c_bx = news28c_x + int(news28c_w * 0.3)
    news28c_by = news28c_y + news28c_h - 46
    news28c_draw.polygon([(news28c_bx, news28c_by), (news28c_bx + 70, news28c_by), (news28c_bx + 58, news28c_by + 16), (news28c_bx + 12, news28c_by + 16)], fill=(200, 90, 40))
    news28c_draw.rectangle([news28c_bx + 32, news28c_by - 22, news28c_bx + 36, news28c_by], fill=(90, 70, 50))
    news28c_draw.polygon([(news28c_bx + 36, news28c_by - 22), (news28c_bx + 60, news28c_by - 8), (news28c_bx + 36, news28c_by - 2)], fill=(255, 255, 255))
    news28c_rx = news28c_x + news28c_w - 52
    news28c_ry = news28c_y + 12
    news28c_draw.ellipse([news28c_rx, news28c_ry, news28c_rx + 30, news28c_ry + 30], outline=NEWS28C_RED, width=4)
    news28c_draw.ellipse([news28c_rx + 9, news28c_ry + 9, news28c_rx + 21, news28c_ry + 21], outline=NEWS28C_RED, width=3)
    news28c_draw.arc([news28c_x + 14, news28c_y + news28c_h - 24, news28c_x + 70, news28c_y + news28c_h - 4], 180, 360, fill=(255, 255, 255), width=2)
    news28c_draw.arc([news28c_x + news28c_w - 80, news28c_y + news28c_h - 24, news28c_x + news28c_w - 24, news28c_y + news28c_h - 4], 180, 360, fill=(255, 255, 255), width=2)


def news28c_scene_tiangong(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=NEWS28C_SCENE_NIGHT)
    news28c_draw.ellipse([news28c_x + 10, news28c_y + news28c_h - 26, news28c_x + news28c_w - 10, news28c_y + news28c_h + 40], fill=(60, 110, 170))
    news28c_draw.rectangle([news28c_x + 30, news28c_y + 22, news28c_x + news28c_w - 30, news28c_y + 34], fill=(200, 200, 210))
    news28c_draw.rectangle([news28c_x + int(news28c_w / 2) - 10, news28c_y + 14, news28c_x + int(news28c_w / 2) + 10, news28c_y + 44], fill=(170, 170, 185))
    news28c_draw.rectangle([news28c_x + 14, news28c_y + 26, news28c_x + 30, news28c_y + 30], fill=(40, 90, 160))
    news28c_draw.rectangle([news28c_x + news28c_w - 30, news28c_y + 26, news28c_x + news28c_w - 14, news28c_y + 30], fill=(40, 90, 160))
    news28c_stars = [(0.1, 0.1), (0.85, 0.08), (0.7, 0.6), (0.2, 0.55), (0.92, 0.4)]
    news28c_i = 0
    news28c_go = news28c_i < len(news28c_stars)
    while news28c_go:
        news28c_sx = news28c_x + int(news28c_w * news28c_stars[news28c_i][0])
        news28c_sy = news28c_y + int(news28c_h * news28c_stars[news28c_i][1])
        news28c_draw.ellipse([news28c_sx, news28c_sy, news28c_sx + 3, news28c_sy + 3], fill=(255, 255, 220))
        news28c_i = news28c_i + 1
        news28c_go = news28c_i < len(news28c_stars)


def news28c_scene_saudi(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(205, 220, 235))
    news28c_skyline(news28c_draw, news28c_x + 6, news28c_y + news28c_h - 34, news28c_w - 12, 34, (120, 130, 150))
    news28c_bx = news28c_x + int(news28c_w * 0.5)
    news28c_by = news28c_y + 14
    news28c_draw.polygon([(news28c_bx, news28c_by), (news28c_bx + 10, news28c_by + 8), (news28c_bx, news28c_by + 16), (news28c_bx - 10, news28c_by + 8)], fill=(255, 180, 60))
    news28c_draw.ellipse([news28c_bx - 16, news28c_by - 4, news28c_bx + 16, news28c_by + 24], outline=(255, 140, 40), width=2)
    news28c_draw.line([news28c_bx - 34, news28c_by + 34, news28c_bx - 12, news28c_by + 12], fill=(255, 255, 255), width=3)
    news28c_draw.line([news28c_bx + 12, news28c_by + 30, news28c_bx + 34, news28c_by + 8], fill=(255, 255, 255), width=3)
    news28c_draw.ellipse([news28c_x + 14, news28c_y + 8, news28c_x + 34, news28c_y + 24], fill=(255, 255, 255))
    news28c_draw.ellipse([news28c_x + news28c_w - 40, news28c_y + 10, news28c_x + news28c_w - 18, news28c_y + 26], fill=(255, 255, 255))


NEWS28C_SCENES = {
    "taiwan": news28c_scene_taiwan,
    "kunar": news28c_scene_kunar,
    "drones": news28c_scene_drones,
    "victoria": news28c_scene_victoria,
    "myanmar": news28c_scene_myanmar,
    "netanyahu": news28c_scene_netanyahu,
    "quake": news28c_scene_quake,
    "macys": news28c_scene_macys,
    "falklands": news28c_scene_falklands,
    "funeral": news28c_scene_funeral,
    "crete": news28c_scene_crete,
    "tiangong": news28c_scene_tiangong,
    "saudi": news28c_scene_saudi,
}

NEWS28C_STATUS_FILL = {
    "OFFICIAL": NEWS28C_NAVY,
    "CONFIRMED": NEWS28C_GREEN,
    "REPORTED": NEWS28C_ORANGE,
    "CLAIM": NEWS28C_RED,
}


def news28c_draw_card(news28c_img, news28c_draw, news28c_card, news28c_x, news28c_y, news28c_w, news28c_h, news28c_hero):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=NEWS28C_CARD, outline=NEWS28C_LINE, width=1)
    news28c_accent = news28c_card["accent"]
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + 4], fill=news28c_accent)
    news28c_scene_final = 50
    if news28c_hero:
        news28c_scene_final = 60
    news28c_layer = Image.new("RGB", (news28c_w, news28c_scene_final), NEWS28C_SCENE_SKY)
    news28c_layer_draw = ImageDraw.Draw(news28c_layer)
    news28c_scene_fn = NEWS28C_SCENES[news28c_card["scene"]]
    news28c_scene_fn(news28c_layer_draw, 0, 0, news28c_w, news28c_scene_final)
    news28c_img.paste(news28c_layer, (news28c_x, news28c_y + 4))
    news28c_tag_font = news28c_sans(10, True)
    news28c_status = news28c_card["status"]
    news28c_tag_fill = NEWS28C_STATUS_FILL[news28c_status]
    news28c_tag_w = int(news28c_draw.textlength(news28c_status, font=news28c_tag_font)) + 12
    news28c_tag_x = news28c_x + news28c_w - news28c_tag_w - 6
    news28c_tag_y = news28c_y + 10
    news28c_draw.rounded_rectangle([news28c_tag_x, news28c_tag_y, news28c_tag_x + news28c_tag_w, news28c_tag_y + 16], radius=8, fill=news28c_tag_fill)
    news28c_draw.text((news28c_tag_x + 6, news28c_tag_y + 2), news28c_status, font=news28c_tag_font, fill=(255, 255, 255))
    news28c_number_badge(news28c_draw, news28c_x + 4, news28c_y + 8, news28c_card["num"])
    news28c_big = news28c_card["big"]
    news28c_has_big = len(news28c_big) > 0
    news28c_big_y = news28c_y + 4 + news28c_scene_final - 30
    news28c_big_font = news28c_serif(24)
    news28c_big_x = news28c_x + 8
    news28c_big_w = int(news28c_draw.textlength(news28c_big, font=news28c_big_font))
    if news28c_has_big:
        news28c_draw.rectangle([news28c_big_x - 4, news28c_big_y - 2, news28c_big_x + news28c_big_w + 6, news28c_big_y + 28], fill=(255, 255, 255))
        news28c_draw.text((news28c_big_x, news28c_big_y), news28c_big, font=news28c_big_font, fill=NEWS28C_RED)
    news28c_text_y = news28c_y + 4 + news28c_scene_final + 5
    news28c_region_font = news28c_sans(10, True)
    news28c_region = news28c_card["region"] + " · " + news28c_card["field"]
    news28c_region_wide = news28c_draw.textlength(news28c_region, font=news28c_region_font)
    news28c_region_fits = news28c_region_wide <= news28c_w - 16
    news28c_region_shown = news28c_region
    if news28c_region_fits is False:
        news28c_region_shown = news28c_card["region"]
    news28c_draw.text((news28c_x + 8, news28c_text_y), news28c_region_shown, font=news28c_region_font, fill=NEWS28C_RED)
    news28c_head_y = news28c_text_y + 13
    news28c_head_picked = 16
    news28c_leading_picked = 19
    if news28c_hero:
        news28c_head_picked = 19
        news28c_leading_picked = 22
    news28c_head_font = news28c_serif(news28c_head_picked)
    news28c_head_lines = news28c_wrap(news28c_draw, news28c_card["title"], news28c_head_font, news28c_w - 16)
    news28c_head_capped = news28c_head_lines[:2]
    news28c_hr = 0
    news28c_hgo = news28c_hr < len(news28c_head_capped)
    while news28c_hgo:
        news28c_hline = news28c_head_capped[news28c_hr]
        news28c_hyy = news28c_head_y + news28c_hr * news28c_leading_picked
        news28c_draw.text((news28c_x + 8, news28c_hyy), news28c_hline, font=news28c_head_font, fill=NEWS28C_INK)
        news28c_hr = news28c_hr + 1
        news28c_hgo = news28c_hr < len(news28c_head_capped)
    news28c_body_y = news28c_head_y + len(news28c_head_capped) * news28c_leading_picked + 2
    news28c_body_font = news28c_sans(11, False)
    news28c_body_end = news28c_text_block(news28c_draw, news28c_x + 8, news28c_body_y, news28c_card["body"], news28c_body_font, news28c_w - 16, 13, NEWS28C_INK, 2)
    news28c_src_y = news28c_y + news28c_h - 14
    news28c_src_font = news28c_sans(10, False)
    news28c_src_text = news28c_card["source"]
    news28c_draw.text((news28c_x + 8, news28c_src_y), news28c_src_text, font=news28c_src_font, fill=NEWS28C_GREY)


NEWS28C_HERO_CARDS = [
    {"num": 1, "region": "TAIPEI · EAST ASIA", "field": "ELECTION", "status": "CONFIRMED", "scene": "taiwan", "accent": NEWS28C_RED, "big": "53.7%", "title": "KMT keeps Taipei and 11 posts; DPP doubles to 10", "body": "Chiang Wan-an re-elected mayor with 53.7%. KMT 11, DPP 10 of 22. Nuclear referendum passes.", "source": "08:00 UTC polls close · Focus Taiwan/CNA · AP"},
    {"num": 2, "region": "ASADABAD, KUNAR · S. ASIA", "field": "DISASTER", "status": "OFFICIAL", "scene": "kunar", "accent": NEWS28C_RED, "big": "10 DEAD", "title": "Blast beside Afghan school kills 10, 110 hurt", "body": "Explosives depot blew up beside a school; most dead are pupils. Officials blame a mining depot.", "source": "≈05:00 UTC · Interior Ministry · AP · Reuters"},
    {"num": 3, "region": "MOSCOW · EUROPE", "field": "WAR", "status": "CLAIM", "scene": "drones", "accent": NEWS28C_NAVY, "big": "1,246", "title": "Russia says it downed 1,246 Ukrainian drones", "body": "Moscow claims a record overnight count; Kyiv says Russian drones killed at least 10 in Ukraine.", "source": "Overnight · Russian MoD · Reuters · AP"},
]

NEWS28C_ROW_CARDS = [
    {"num": 4, "region": "MELBOURNE · OCEANIA", "field": "ELECTION", "status": "CONFIRMED", "scene": "victoria", "accent": NEWS28C_BLUE, "big": "12 YRS", "title": "Victoria votes Labor out", "body": "Coalition sweeps in; Jess Wilson to be premier.", "source": "09:30 UTC · ABC · Guardian"},
    {"num": 5, "region": "MOE BYE · SE ASIA", "field": "CONFLICT", "status": "REPORTED", "scene": "myanmar", "accent": NEWS28C_ORANGE, "big": "≈20", "title": "Myanmar air strike hits a wedding", "body": "About 20 dead, children among them, a rights group says.", "source": "≈12:00 UTC · AFP · Al Jazeera"},
    {"num": 6, "region": "JERUSALEM · MID. EAST", "field": "POLITICS", "status": "CONFIRMED", "scene": "netanyahu", "accent": NEWS28C_TEAL, "big": "", "title": "Netanyahu offers Eisenkot first turn", "body": "Rotation deal offered; no answer yet.", "source": "≈18:00 UTC · Times of Israel"},
    {"num": 7, "region": "LOS ANGELES · N. AMERICA", "field": "EARTHQUAKE", "status": "OFFICIAL", "scene": "quake", "accent": NEWS28C_BROWN, "big": "M5.0", "title": "M5.0 quake shakes Los Angeles", "body": "Strongest in 12 years, USGS says. 40+ aftershocks.", "source": "17:30 UTC · USGS · NBC · CBS LA"},
    {"num": 8, "region": "NEW YORK · N. AMERICA", "field": "CULTURE", "status": "CONFIRMED", "scene": "macys", "accent": NEWS28C_PURPLE, "big": "100th", "title": "Macy's 100th parade delayed", "body": "First weather postponement ever: 2 days late.", "source": "13:30 UTC · CBS New York · ABC"},
    {"num": 9, "region": "FALKLANDS · S. ATLANTIC", "field": "LAW", "status": "OFFICIAL", "scene": "falklands", "accent": NEWS28C_BLUE, "big": "18–3", "title": "Sea court rejects Falklands oil halt", "body": "Vote 18–3; Sea Lion drilling goes ahead.", "source": "ITLOS, Hamburg · Reuters · CNN · BBC"},
    {"num": 10, "region": "E. CAPE · AFRICA", "field": "MEMORIAL", "status": "OFFICIAL", "scene": "funeral", "accent": NEWS28C_GREEN, "big": "AGED 71", "title": "S. Africa buries Mlambo-Ngcuka", "body": "First woman deputy president, died 20 Nov.", "source": "≈08:00 UTC · SABC · Presidency"},
    {"num": 11, "region": "CRETE · EUROPE", "field": "SOCIETY", "status": "CONFIRMED", "scene": "crete", "accent": NEWS28C_TEAL, "big": "≈1,000", "title": "1,000 migrants reach Crete", "body": "About 1,000 landed in a day, coast guard says.", "source": "Sat · Reuters · AP"},
    {"num": 12, "region": "TIANGONG · SPACE", "field": "SCIENCE", "status": "OFFICIAL", "scene": "tiangong", "accent": NEWS28C_NAVY, "big": "", "title": "Tiangong crews hand over in orbit", "body": "Shenzhou crews swap in orbit. Zeeshan Ali among them.", "source": "Sat · CMSA via Xinhua"},
    {"num": 13, "region": "RIYADH · MID. EAST", "field": "CONFLICT", "status": "CLAIM", "scene": "saudi", "accent": NEWS28C_RED, "big": "", "title": "Saudis shoot down Houthi missile", "body": "Aimed at the capital, Riyadh, the Saudi coalition says.", "source": "Sat · Saudi coalition · AFP"},
]

NEWS28C_BRIEFS = [
    (14, "Kamchatka", "Deep M6.7 quake, no damage", "USGS"),
    (15, "Tirana", "Student protest turns violent; 30+ hurt", "Reuters"),
    (16, "Kyiv", "Holodomor famine day marked", "Presidency"),
    (17, "Kyiv", "Russian drones kill 1, hurt 5", "Ukrinform"),
    (18, "Bryansk", "Russia says drone hit a bus; 9 hurt", "Reuters"),
    (19, "Yemen", "Houthis report air strikes on Sanaa, Mokha", "Tol"),
    (20, "West Bank", "Settlers wound 6", "Anadolu"),
    (21, "Paris", "8 nations urge a Palestinian vote", "France 24"),
    (22, "Saly, Senegal", "Beach soccer Africa Cup opens", "CAF"),
    (23, "New Delhi", "WHO urges measles action", "WHO"),
    (24, "Virginia", "51 measles cases since October", "Free Press"),
    (25, "Wyoming", "Up to 18in of snow forecast", "NWS"),
    (26, "Kazakhstan", "Cyclone brings snow", "Kazhydromet"),
    (27, "Peru, Ecuador", "El Niño rains bring floods", "AP"),
    (28, "Honduras", "Bus crash kills at least 8", "La Prensa"),
    (29, "DR Congo", "Families flee army–M23 clashes", "SABC"),
    (30, "Algiers", "Algeria holds local elections", "APS"),
    (31, "Nigeria", "Voting machines tested", "Daily News Egypt"),
    (32, "Sarawak", "State poll nominations close", "Bernama"),
    (33, "US", "Small Business Saturday shopping day", "SBA"),
    (34, "Atlanta", "Braves sign pitcher Mahle for $40m", "Braves"),
    (35, "Qatar", "George Russell takes F1 pole", "F1"),
    (36, "Tokyo", "Malinin wins NHK Trophy skating", "AP"),
]

NEWS28C_PINS = [
    (1, 0.82, 0.30), (2, 0.68, 0.32), (3, 0.50, 0.16), (4, 0.88, 0.78),
    (5, 0.74, 0.42), (6, 0.58, 0.44), (7, 0.14, 0.38), (8, 0.20, 0.36),
    (9, 0.28, 0.72), (10, 0.58, 0.72), (11, 0.545, 0.30), (12, 0.95, 0.12),
    (13, 0.63, 0.48),
]


def news28c_draw_map(news28c_draw, news28c_x, news28c_y, news28c_w, news28c_h):
    news28c_draw.rectangle([news28c_x, news28c_y, news28c_x + news28c_w, news28c_y + news28c_h], fill=(225, 232, 240), outline=NEWS28C_LINE, width=1)
    news28c_land = (205, 190, 160)
    news28c_shapes = [(0.01, 0.12, 0.24, 0.72), (0.24, 0.55, 0.36, 0.95), (0.47, 0.10, 0.60, 0.42), (0.47, 0.42, 0.62, 0.92), (0.60, 0.08, 0.86, 0.55), (0.84, 0.62, 0.96, 0.92)]
    news28c_s = 0
    news28c_sgo = news28c_s < len(news28c_shapes)
    while news28c_sgo:
        news28c_shape = news28c_shapes[news28c_s]
        news28c_sx0 = news28c_x + int(news28c_w * news28c_shape[0])
        news28c_sy0 = news28c_y + int(news28c_h * news28c_shape[1])
        news28c_sx1 = news28c_x + int(news28c_w * news28c_shape[2])
        news28c_sy1 = news28c_y + int(news28c_h * news28c_shape[3])
        news28c_draw.ellipse([news28c_sx0, news28c_sy0, news28c_sx1, news28c_sy1], fill=news28c_land)
        news28c_s = news28c_s + 1
        news28c_sgo = news28c_s < len(news28c_shapes)
    news28c_i = 0
    news28c_go = news28c_i < len(NEWS28C_PINS)
    while news28c_go:
        news28c_pin = NEWS28C_PINS[news28c_i]
        news28c_px = news28c_x + int(news28c_w * news28c_pin[1])
        news28c_py = news28c_y + int(news28c_h * news28c_pin[2])
        news28c_draw.ellipse([news28c_px - 8, news28c_py - 8, news28c_px + 8, news28c_py + 8], fill=NEWS28C_RED, outline=(255, 255, 255), width=1)
        news28c_font_obj = news28c_sans(10, True)
        news28c_label = str(news28c_pin[0])
        news28c_tw = news28c_draw.textlength(news28c_label, font=news28c_font_obj)
        news28c_draw.text((news28c_px - news28c_tw / 2, news28c_py - 7), news28c_label, font=news28c_font_obj, fill=(255, 255, 255))
        news28c_i = news28c_i + 1
        news28c_go = news28c_i < len(NEWS28C_PINS)


def news28c_build():
    news28c_img = Image.new("RGB", (NEWS28C_W, NEWS28C_H), NEWS28C_PAPER)
    news28c_draw = ImageDraw.Draw(news28c_img)
    news28c_draw.rectangle([0, 0, NEWS28C_W, 26], fill=NEWS28C_NAVY)
    news28c_top_font = news28c_sans(11, True)
    news28c_draw.text((10, 7), "THE WORLD IN ONE DAY", font=news28c_top_font, fill=NEWS28C_GOLD)
    news28c_top_right = "36 STORIES · 9 REGIONS · 8 FIELDS · 13 DRAWN SCENES · ALL FROM SAT 28 NOV 2026"
    news28c_tr_w = news28c_draw.textlength(news28c_top_right, font=news28c_top_font)
    news28c_draw.text((NEWS28C_W - 10 - news28c_tr_w, 7), news28c_top_right, font=news28c_top_font, fill=(255, 255, 255))
    news28c_mast_font = news28c_serif(54)
    news28c_mast = "Saturday 28 November 2026"
    news28c_mw = news28c_draw.textlength(news28c_mast, font=news28c_mast_font)
    news28c_draw.text(((NEWS28C_W - news28c_mw) / 2, 30), news28c_mast, font=news28c_mast_font, fill=NEWS28C_INK)
    news28c_sub_font = news28c_serif_plain(15)
    news28c_sub = "Taiwan and Victoria vote, a blast beside an Afghan school kills 10, Russia claims 1,246 drones downed"
    news28c_sw = news28c_draw.textlength(news28c_sub, font=news28c_sub_font)
    news28c_draw.text(((NEWS28C_W - news28c_sw) / 2, 96), news28c_sub, font=news28c_sub_font, fill=NEWS28C_RED)
    news28c_draw.line([10, 118, NEWS28C_W - 10, 118], fill=NEWS28C_INK, width=1)
    news28c_numbers = [("1,246", "drones: Russia's claim"), ("10", "dead, Kunar school blast"), ("110", "hurt in Kunar blast"), ("53.7%", "KMT's vote in Taipei"), ("12 yrs", "of Labor rule end, Victoria"), ("100th", "Macy's parade, NYC")]
    news28c_nw = (NEWS28C_W - 20) / 6
    news28c_n = 0
    news28c_ngo = news28c_n < len(news28c_numbers)
    while news28c_ngo:
        news28c_nx = 10 + news28c_n * news28c_nw
        news28c_big_font = news28c_serif(26)
        news28c_draw.text((news28c_nx + 4, 122), news28c_numbers[news28c_n][0], font=news28c_big_font, fill=NEWS28C_RED)
        news28c_lab_font = news28c_sans(10, False)
        news28c_draw.text((news28c_nx + 4, 152), news28c_numbers[news28c_n][1], font=news28c_lab_font, fill=NEWS28C_INK)
        news28c_n = news28c_n + 1
        news28c_ngo = news28c_n < len(news28c_numbers)
    news28c_draw.line([10, 170, NEWS28C_W - 10, 170], fill=NEWS28C_INK, width=1)
    news28c_tally = [("EUROPE 8", NEWS28C_BLUE), ("ASIA 7", NEWS28C_TEAL), ("N. AMERICA 7", NEWS28C_GREEN), ("MIDDLE EAST 5", NEWS28C_ORANGE), ("AFRICA 5", NEWS28C_BROWN), ("S. AMERICA 2", NEWS28C_PURPLE), ("OCEANIA 1", NEWS28C_GREY), ("SPACE 1", NEWS28C_NAVY)]
    news28c_tx = 10
    news28c_t = 0
    news28c_tgo = news28c_t < len(news28c_tally)
    while news28c_tgo:
        news28c_tf = news28c_sans(10, True)
        news28c_tw2 = news28c_pill(news28c_draw, news28c_tx, 176, news28c_tally[news28c_t][0], news28c_tf, news28c_tally[news28c_t][1], (255, 255, 255))
        news28c_tx = news28c_tx + news28c_tw2 + 8
        news28c_t = news28c_t + 1
        news28c_tgo = news28c_t < len(news28c_tally)
    news28c_draw.rectangle([0, 198, NEWS28C_W, 220], fill=NEWS28C_NAVY)
    news28c_utc_font = news28c_sans(11, True)
    news28c_utc = "SATURDAY IN UTC  ≈05:00 Kunar blast · 08:00 Taiwan polls close · 09:30 Victoria concession · 13:15 Kamchatka M6.7 · 17:30 LA quake · 20:00 Libertadores"
    news28c_draw.text((10, 204), news28c_utc, font=news28c_utc_font, fill=(255, 255, 255))
    news28c_hero_y = 226
    news28c_hero_h = 170
    news28c_hero_w = 324
    news28c_gap = 8
    news28c_h = 0
    news28c_hgo = news28c_h < len(NEWS28C_HERO_CARDS)
    while news28c_hgo:
        news28c_hx = 10 + news28c_h * (news28c_hero_w + news28c_gap)
        news28c_draw_card(news28c_img, news28c_draw, NEWS28C_HERO_CARDS[news28c_h], news28c_hx, news28c_hero_y, news28c_hero_w, news28c_hero_h, True)
        news28c_h = news28c_h + 1
        news28c_hgo = news28c_h < len(NEWS28C_HERO_CARDS)
    news28c_row_y = 404
    news28c_row_h = 152
    news28c_card_w = 192
    news28c_r = 0
    news28c_rgo = news28c_r < len(NEWS28C_ROW_CARDS)
    while news28c_rgo:
        news28c_row_idx = news28c_r // 5
        news28c_col_idx = news28c_r % 5
        news28c_cx = 10 + news28c_col_idx * (news28c_card_w + news28c_gap)
        news28c_cy = news28c_row_y + news28c_row_idx * (news28c_row_h + news28c_gap)
        news28c_draw_card(news28c_img, news28c_draw, NEWS28C_ROW_CARDS[news28c_r], news28c_cx, news28c_cy, news28c_card_w, news28c_row_h, False)
        news28c_r = news28c_r + 1
        news28c_rgo = news28c_r < len(NEWS28C_ROW_CARDS)
    news28c_map_y = 724
    news28c_map_h = 72
    news28c_map_w = 640
    news28c_draw_map(news28c_draw, 10, news28c_map_y, news28c_map_w, news28c_map_h)
    news28c_lx = 662
    news28c_ly = news28c_map_y + 2
    news28c_leg_font = news28c_sans(12, True)
    news28c_draw.text((news28c_lx, news28c_ly), "WHERE IT HAPPENED", font=news28c_leg_font, fill=NEWS28C_INK)
    news28c_leg_body = news28c_sans(11, False)
    news28c_draw.text((news28c_lx, news28c_ly + 18), "Pins = picture numbers 1–13.", font=news28c_leg_body, fill=NEWS28C_INK)
    news28c_draw.text((news28c_lx, news28c_ly + 34), "1 Taipei · 2 Kunar · 3 Moscow", font=news28c_leg_body, fill=NEWS28C_INK)
    news28c_draw.text((news28c_lx, news28c_ly + 50), "4 Melbourne · 5 Moe Bye · 6 Jerusalem", font=news28c_leg_body, fill=NEWS28C_INK)
    news28c_draw.text((news28c_lx, news28c_ly + 66), "7 Los Angeles · 8 New York · 9 Falklands", font=news28c_leg_body, fill=NEWS28C_INK)
    news28c_also_y = 804
    news28c_also_font = news28c_serif(16)
    news28c_draw.text((10, news28c_also_y), "ALSO ON SATURDAY 28 NOVEMBER", font=news28c_also_font, fill=NEWS28C_INK)
    news28c_also_sub = news28c_sans(10, False)
    news28c_draw.text((560, news28c_also_y + 4), "23 more stories, each with its source", font=news28c_also_sub, fill=NEWS28C_GREY)
    news28c_draw.line([10, news28c_also_y + 22, NEWS28C_W - 10, news28c_also_y + 22], fill=NEWS28C_INK, width=1)
    news28c_brief_y = news28c_also_y + 30
    news28c_col_w = 328
    news28c_b = 0
    news28c_bgo = news28c_b < len(NEWS28C_BRIEFS)
    while news28c_bgo:
        news28c_col = news28c_b // 8
        news28c_rowb = news28c_b % 8
        news28c_bx = 10 + news28c_col * news28c_col_w
        news28c_by = news28c_brief_y + news28c_rowb * 14
        news28c_brief = NEWS28C_BRIEFS[news28c_b]
        news28c_bnum_font = news28c_sans(11, True)
        news28c_btext_font = news28c_sans(11, False)
        news28c_bnum = str(news28c_brief[0])
        news28c_draw.text((news28c_bx, news28c_by), news28c_bnum, font=news28c_bnum_font, fill=NEWS28C_RED)
        news28c_bnum_w = news28c_draw.textlength(news28c_bnum, font=news28c_bnum_font) + 5
        news28c_bline = news28c_brief[1] + ": " + news28c_brief[2] + " " + news28c_brief[3]
        news28c_draw.text((news28c_bx + news28c_bnum_w, news28c_by), news28c_bline, font=news28c_btext_font, fill=NEWS28C_INK)
        news28c_b = news28c_b + 1
        news28c_bgo = news28c_b < len(NEWS28C_BRIEFS)
    news28c_date_y = 958
    news28c_draw.rectangle([10, news28c_date_y, NEWS28C_W - 10, news28c_date_y + 38], outline=NEWS28C_RED, width=2)
    news28c_date_font = news28c_sans(11, True)
    news28c_date_body = news28c_sans(11, False)
    news28c_draw.text((16, news28c_date_y + 4), "DATE CHECK", font=news28c_date_font, fill=NEWS28C_RED)
    news28c_draw.text((110, news28c_date_y + 4), "Every story here happened or was first reported on Saturday 28 November 2026 (any time zone).", font=news28c_date_body, fill=NEWS28C_INK)
    news28c_draw.text((16, news28c_date_y + 21), "Left out: US bank failure · Black Friday · Kenya verdict · German budget · MSF Gaza strike (all Fri 27) · Pacific Archer (Thu 26) · Spain votes (Sun 29).", font=news28c_date_body, fill=NEWS28C_INK)
    news28c_foot_y = 1002
    news28c_foot_font = news28c_sans(11, False)
    news28c_draw.text((10, news28c_foot_y), "HOW SURE:  OFFICIAL an authority's own record  ·  CONFIRMED 2+ outlets  ·  REPORTED witnesses or one outlet  ·  CLAIM one side, unverified", font=news28c_foot_font, fill=NEWS28C_INK)
    news28c_draw.text((10, news28c_foot_y + 13), "≈ approx. time · no markets open on a Saturday: no closing prices shown · all art drawn, no photos", font=news28c_foot_font, fill=NEWS28C_GREY)
    return news28c_img


news28c_result_img = news28c_build()
news28c_result_img.save("entry.png", format="PNG")
print("saved entry.png")
