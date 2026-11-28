# -*- coding: utf-8 -*-
"""原创配图生成：《第 37 课 摄像头布线安装与双绞线选型》2 张图，风格与仓库既有配图一致。"""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.expanduser("~/workspace/ai-cable/布线培训配图")
os.makedirs(OUT, exist_ok=True)
FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

BG = (237, 240, 244); INK = (28, 43, 58); BLUE = (47, 109, 179); PURPLE = (138, 75, 175)
CELL = (220, 230, 242); NOTE = (90, 107, 125); GREEN = (39, 142, 84); ORANGE = (224, 122, 26)
RED = (199, 44, 43); YELLOW = (240, 190, 20); WHITE = (255, 255, 255); LIGHT = (248, 249, 251)

def F(size, bold=True):
    return ImageFont.truetype(FB if bold else FR, size)

def canvas(w, h):
    im = Image.new("RGB", (w, h), BG)
    return im, ImageDraw.Draw(im)

def title(d, w, text, size=46):
    tw = d.textlength(text, font=F(size))
    d.text(((w - tw) / 2, 26), text, font=F(size), fill=INK)

def box(d, xy, fill, outline, width=3, radius=18):
    d.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def ctext(d, cx, y, text, size, color=INK, bold=True):
    f = F(size, bold)
    tw = d.textlength(text, font=f)
    d.text((cx - tw / 2, y), text, font=f, fill=color)

def arrow(d, x1, y, x2, color=INK, width=5):
    d.line([x1, y, x2, y], fill=color, width=width)
    d.polygon([(x2, y), (x2 - 16, y - 9), (x2 - 16, y + 9)], fill=color)

# ---------- 图36 PoE 链路与 100 米信道 ----------
W, H = 1680, 940
im, d = canvas(W, H)
title(d, W, "摄像机 PoE 链路与 100 米信道")
ctext(d, W / 2, 92, "信道总长 ≤ 100 m（TIA 口径）：水平线缆 ≤ 90 m ＋ 两端跳线各 ≤ 5 m", 32, BLUE)

boxes = [
    ("PoE 交换机", "设备间", BLUE),
    ("配线架", "母头端接", BLUE),
    ("点位接线盒", "墙面 / 吊顶", GREEN),
    ("IP 摄像机", "枪机 / 球机", ORANGE),
]
bw, bh, gap, x0, y0 = 330, 170, 86, 60, 240
segs = ["跳线 ≤ 5 m", "水平线缆 ≤ 90 m", "尾线 ≤ 5 m"]
for i, (t1, t2, c) in enumerate(boxes):
    x = x0 + i * (bw + gap)
    box(d, (x, y0, x + bw, y0 + bh), WHITE, c, 4)
    ctext(d, x + bw / 2, y0 + 34, t1, 40)
    ctext(d, x + bw / 2, y0 + 100, t2, 30, NOTE, False)
    if i < 3:
        arrow(d, x + bw + 8, y0 + bh / 2, x + bw + gap - 8)
        ctext(d, x + bw + gap / 2, y0 + bh + 22, segs[i], 28, INK)

# PoE 等级条
y1 = 520
box(d, (60, y1, W - 60, y1 + 120), CELL, BLUE, 3)
ctext(d, W / 2, y1 + 18, "PoE 等级按摄像机铭牌最大功率选（含红外、加热、云台全开）", 32)
ctext(d, W / 2, y1 + 66, "802.3af 15.4 W/口　·　802.3at 30 W/口　·　802.3bt 60 W/口", 32, BLUE)

y2 = 690
ctext(d, W / 2, y2, "超过 100 m 怎么办（三选一，不许硬拉长线）", 34, RED)
for i, t in enumerate(["中间加 PoE 交换机 / 中继", "光纤到点位附近 ＋ 媒体转换", "PoE 延长器（多一级多一处故障点）"]):
    x = 60 + i * 533
    box(d, (x, y2 + 60, x + 500, y2 + 150), LIGHT, RED, 3)
    ctext(d, x + 250, y2 + 92, t, 26)
im.save(os.path.join(OUT, "36-PoE链路与信道.png"))
print("fig36 ok")

# ---------- 图37 双绞线选型决策 ----------
W, H = 1680, 1080
im, d = canvas(W, H)
title(d, W, "双绞线选型：一根线定版前过五问")
rows = [
    ("1 有室外段？", "室外型 CMX：抗紫外 ＋ 防水胶填充", "室内线出室外，一两个夏天就脆化进水"),
    ("2 过增压吊顶（plenum）？", "护套等级 CMP", "普通护套过增压区，验收与消防都过不了"),
    ("3 与动力线长距并行 / 强干扰？", "F/UTP 屏蔽线 ＋ 全链路屏蔽件 ＋ 两端接地", "只换线不换件、屏蔽悬空 ＝ 白花钱"),
    ("4 类别定哪档？", "默认 Cat6 纯铜（按图纸与规格书，不自降）", "摄像机带宽不是瓶颈，供电余量与验收才是"),
    ("5 实芯还是多股？", "水平布线 ＝ 实芯 solid；跳线 ＝ 多股 stranded", "多股当水平线拉长距、实芯当跳线天天拔插，都错"),
]
y = 110
box(d, (60, y, W - 60, y + 84), BLUE, BLUE, 3)
ctext(d, W / 2, y + 22, "从第 1 问往下过：命中哪问，先按哪问定，再继续往下", 32, WHITE)
y += 118
for q, a, note in rows:
    box(d, (60, y, 560, y + 118), CELL, BLUE, 3)
    ctext(d, 310, y + 40, q, 30)
    arrow(d, 575, y + 59, 640)
    box(d, (655, y, W - 60, y + 118), WHITE, GREEN, 3)
    d.text((685, y + 16), a, font=F(29), fill=INK)
    d.text((685, y + 66), note, font=F(25, False), fill=NOTE)
    y += 138
box(d, (60, y + 6, W - 60, y + 122), (250, 232, 232), RED, 4)
ctext(d, W / 2, y + 20, "导体红线：只用纯铜（Bare Copper）", 34, RED)
ctext(d, W / 2, y + 66, "CCA 铜包铝：电阻大、PoE 压降与发热超标、认证过不了 —— 整批退货，不议价接收", 27, INK, False)
im.save(os.path.join(OUT, "37-双绞线选型决策.png"))
print("fig37 ok")
