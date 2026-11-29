# -*- coding: utf-8 -*-
"""案例29配图：摄像头普查——面板分段对应与五类状态。通用示例，无真实项目信息。"""
from PIL import Image, ImageDraw, ImageFont

FB = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
FR = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

def F(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)

W, H = 1240, 900
img = Image.new("RGB", (W, H), "#ffffff")
d = ImageDraw.Draw(img)

NAVY = "#101820"; GOLD = "#e8b12d"; INK = "#1c2b38"; SUB = "#5b6b7a"; LINE = "#d5dfe4"
GREEN = "#2e7d46"; ORANGE = "#d97a1f"; RED = "#c0392b"; GREY = "#8a97a3"; LGREY = "#cfd8de"

d.text((48, 36), "摄像头普查：先建对应表，再分状态", font=F(40, True), fill=NAVY)
d.text((48, 92), "面板分段对应（示例） · 标签格式：摄像头号-面板-端口", font=F(24), fill=SUB)

def panel(x, y, w, title, rows):
    d.rounded_rectangle([x, y, x + w, y + 218], 14, outline=NAVY, width=3)
    d.rounded_rectangle([x, y, x + w, y + 58], 14, fill=NAVY)
    d.rectangle([x, y + 30, x + w, y + 58], fill=NAVY)
    d.text((x + 22, y + 13), title, font=F(26, True), fill=GOLD)
    cy = y + 78
    for label, color, note in rows:
        d.rounded_rectangle([x + 22, cy, x + 210, cy + 44], 8, fill=color)
        d.text((x + 36, cy + 8), label, font=F(23, True), fill="#ffffff")
        d.text((x + 228, cy + 9), note, font=F(23), fill=INK)
        cy += 58

panel(48, 150, 1144, "面板一（48 口）",
      [("P1 – P48", NAVY, "依次对应摄像头 1 – 48 号")])
panel(48, 396, 1144, "面板二（48 口）",
      [("P1 – P33", NAVY, "依次对应摄像头 49 – 81 号"),
       ("P34 – P48", LGREY, "空口：只登记，不派工")])

d.text((48, 648), "五类状态（每点只记一类）", font=F(28, True), fill=NAVY)
items = [("正常 69", GREEN), ("不亮 2", ORANGE), ("故障异常 1", RED),
         ("未装 9", GREY), ("空口 15", LGREY)]
x = 48
for label, color in items:
    tw = d.textlength(label, font=F(24, True))
    d.rounded_rectangle([x, 696, x + tw + 36, 696 + 52], 10, fill=color)
    d.text((x + 18, 696 + 11), label, font=F(24, True), fill="#ffffff")
    x += tw + 52

d.text((48, 782), "故障率分母 = 已装数（72），不是总点位数（81）；未装与空口不是故障。",
       font=F(24), fill=SUB)
d.text((48, 822), "Census rule: build the mapping first, classify second, count last.",
       font=F(22), fill=SUB)

out = "布线培训配图/38-摄像头普查对应与状态.png"
img.save(out)
print("saved", out)
