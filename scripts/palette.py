#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
book-dossier / palette.py
把"这本书的气质"变成一组能通过对比度校验的设计 token。

用法：
  python palette.py --cover 封面.jpg --genre argument \
      --temperament warm=78,light=62,intensity=45 --name BookDossier

  python palette.py --hue 212 --sat .55 --genre scifi --temperament warm=20,light=28,intensity=80

  # 只想知道封面抽出了哪些候选色
  python palette.py --cover 封面.jpg --probe

输出：可直接粘进 dossier-template.html 的 token 块 + 对比度报告。
依赖：Pillow（仅取色需要），其余纯标准库。
"""

import argparse
import colorsys
import json
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

# ---------------------------------------------------------------- 颜色基础

def _lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    r, g, b = rgb
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def contrast(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def hsl(h, s, l):
    """HSL -> (r,g,b) 0-255，h 为 0-360。"""
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360.0, l, s)
    return (round(r * 255), round(g * 255), round(b * 255))


def hexs(rgb):
    return "#%02X%02X%02X" % rgb


def rgb_to_hsl(rgb):
    r, g, b = [c / 255.0 for c in rgb]
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h * 360.0, s, l


def mix(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---------------------------------------------------------------- 封面取色

def extract(cover, top=6):
    """从封面抽候选色：按 色度×面积 打分，滤掉近黑/近白/近灰。"""
    from PIL import Image

    im = Image.open(cover).convert("RGB")
    im.thumbnail((80, 120), Image.LANCZOS)
    raw = im.tobytes()
    px = [(raw[i], raw[i + 1], raw[i + 2]) for i in range(0, len(raw), 3)]

    bins = {}
    for r, g, b in px:
        h, s, l = rgb_to_hsl((r, g, b))
        if l < 0.10 or l > 0.94 or s < 0.07:   # 黑/白/灰不参与
            continue
        key = (int(h // 12), int(s * 8), int(l * 8))
        n, rs, gs, bs = bins.get(key, (0, 0, 0, 0))
        bins[key] = (n + 1, rs + r, gs + g, bs + b)

    cands = []
    for (hk, sk, lk), (n, rs, gs, bs) in bins.items():
        rgb = (rs // n, gs // n, bs // n)
        h, s, l = rgb_to_hsl(rgb)
        # 面积 × 饱和度；中间明度略微加权（太亮太暗都不适合当强调色）
        mid = 1.0 - abs(l - 0.5) * 0.8
        score = n * (0.35 + s) * mid
        cands.append({"rgb": rgb, "h": h, "s": s, "l": l,
                      "area": n / len(px), "score": score})

    cands.sort(key=lambda c: -c["score"])

    # 去重：色相太近的只留高分那个
    out = []
    for c in cands:
        if any(min(abs(c["h"] - o["h"]), 360 - abs(c["h"] - o["h"])) < 22
               and abs(c["l"] - o["l"]) < 0.18 for o in out):
            continue
        out.append(c)
        if len(out) >= top:
            break
    return out


def pick_anchor(cands, warm):
    """warm 0-100：偏冷时优先取色相靠蓝的候选，偏暖时取靠橙红的。

    只接受"能当强调色"的候选：太亮的底色（米白纸底）和太暗的阴影都不算，
    它们面积再大也只是背景，不是这本书的识别色。
    """
    usable = [c for c in cands if 0.14 <= c["l"] <= 0.70 and c["s"] >= 0.22]
    if not usable:
        return None

    def fit(c):
        want = 30.0 if warm >= 50 else 210.0      # 理想色相
        d = min(abs(c["h"] - want), 360 - abs(c["h"] - want))
        return -d * 0.6 + c["s"] * 100 * 0.4 + c["area"] * 100 * 0.2

    return max(usable, key=fit)


# ---------------------------------------------------------------- 推导

def pick_l(h, s, bg, lo, hi, prefer, need=4.6):
    """在 L 区间里找通过对比度门槛、且最接近 prefer 的明度。"""
    best = None
    l = lo
    while l <= hi + 1e-9:
        c = contrast(hsl(h, s, l), bg)
        if c >= need:
            score = abs(l - prefer)
            if best is None or score < best[0]:
                best = (score, l, c)
        l += 0.005
    if best:
        return best[1], best[2]
    # 门槛无法满足：取区间内对比度最高的那端
    l = lo if contrast(hsl(h, s, lo), bg) > contrast(hsl(h, s, hi), bg) else hi
    return l, contrast(hsl(h, s, l), bg)


def derive(anchor_h, anchor_s, temp, mode, anchor_l=None):
    warm, light, inten = temp["warm"], temp["light"], temp["intensity"]
    dark = mode == "dark"
    anchor_l_bright = anchor_l is not None and anchor_l > 0.62

    # 强度 → 饱和度；低强度时往灰里压
    s_main = 0.30 + 0.48 * (inten / 100.0)
    s_main = min(0.86, s_main * (0.55 + 0.75 * min(anchor_s, 0.75)))

    # 亮锚色（金黄/浅粉这类封面大面积高亮）在浅底上会被压成橄榄绿或土黄，
    # 反而丢掉书的识别度；把色相往红侧挪 12°，落到琥珀/赭石区间更接近原意。
    if not dark and anchor_l_bright:
        anchor_h = anchor_h - 12
        s_main = min(0.86, s_main * 1.06)

    # 明度轴 → 底色深浅（浅色模式：越"沉"的书写得越暖暗一点）
    if not dark:
        bg_l = 0.972 - (1 - light / 100.0) * 0.052
        bg_s = 0.05 + 0.09 * (inten / 100.0)
        bg = hsl(anchor_h, bg_s * 0.9, bg_l)
        surface = mix(bg, (255, 255, 255), 0.72)
        ink = hsl(anchor_h, 0.13, 0.105)
        ink2, _ = pick_l(anchor_h, 0.07, bg, 0.34, 0.52, 0.44, need=4.8)
        ink2 = hsl(anchor_h, 0.07, ink2)
        p_l, _ = pick_l(anchor_h, s_main, bg, 0.24, 0.60,
                        0.40 - 0.03 * (inten / 100.0), need=4.65)
        primary = hsl(anchor_h, s_main, p_l)
        soft = hsl(anchor_h, 0.34, 0.935 - 0.01 * (inten / 100.0))
        line = hsl(anchor_h, 0.16, 0.895)
        deep = hsl(anchor_h, min(0.9, s_main + 0.12), max(0.16, p_l - 0.13))
        seg_ls = [p_l, 0.545, 0.695, 0.825]
        seg_s = [s_main, s_main * 0.80, s_main * 0.66, s_main * 0.58]
        bg_dark_default = light < 40
    else:
        bg_l = 0.078
        bg = hsl(anchor_h, 0.16, bg_l)
        surface = hsl(anchor_h, 0.13, 0.135)
        ink = hsl(anchor_h, 0.10, 0.915)
        ink2, _ = pick_l(anchor_h, 0.12, bg, 0.55, 0.78, 0.66, need=4.8)
        ink2 = hsl(anchor_h, 0.12, ink2)
        p_l, _ = pick_l(anchor_h, min(0.72, s_main * 0.78), bg, 0.55, 0.86,
                        0.73, need=4.65)
        primary = hsl(anchor_h, min(0.72, s_main * 0.78), p_l)
        soft = hsl(anchor_h, 0.20, 0.195)
        line = hsl(anchor_h, 0.12, 0.235)
        deep = hsl(anchor_h, 0.55, max(0.18, p_l - 0.16))
        seg_ls = [p_l, 0.50, 0.375, 0.295]
        seg_s = [min(0.72, s_main * 0.78), s_main * 0.42, s_main * 0.30, s_main * 0.24]
        bg_dark_default = True

    # 次级装饰色：同色族内偏 22°、降饱和。只用细线与色块底，不承载正文。
    # 偏移不要再放大：+34° 会把赭石推成黄绿，读起来和主色不是一家。
    tan = hsl(anchor_h + 22, (0.30 + 0.18 * (inten / 100.0)) * 0.62,
              0.60 if not dark else 0.42)

    segs = []
    for i in range(4):
        sh = anchor_h + (0 if i == 0 else (i - 1) * 6)
        ss, sl = seg_s[i], seg_ls[i]
        ink_hex, best = None, 0.0
        for step in range(0, 8):                     # 逐级微调明度直到段内字达标
            cand_l = sl + (0.014 * step if not dark else -0.014 * step)
            c = hsl(sh, ss, cand_l)
            w = contrast(c, (255, 255, 255))
            d = contrast(c, hsl(anchor_h, 0.14, 0.11))
            if max(w, d) >= 4.6:
                ink_hex = "#FFFFFF" if w >= d else hexs(hsl(anchor_h, 0.20, 0.10))
                best, sl = max(w, d), cand_l
                break
        if ink_hex is None:                          # 兜底：取对比更高的那侧
            c = hsl(sh, ss, sl)
            w = contrast(c, (255, 255, 255))
            d = contrast(c, hsl(anchor_h, 0.14, 0.11))
            ink_hex = "#FFFFFF" if w >= d else hexs(hsl(anchor_h, 0.20, 0.10))
            best = max(w, d)
        c = hsl(sh, ss, sl)
        segs.append({"hex": hexs(c), "ink": ink_hex,
                     "cr_ink": round(contrast(c, tuple(
                         int(ink_hex[i:i + 2], 16) for i in (1, 3, 5))), 2)})

    return {
        "mode": mode,
        "bg": hexs(bg), "surface": hexs(surface), "ink": hexs(ink),
        "ink2": hexs(ink2), "primary": hexs(primary), "primary_soft": hexs(soft),
        "primary_deep": hexs(deep), "tan": hexs(tan), "line": hexs(line),
        "seg": segs,
        "_bg": bg, "_ink": ink, "_primary": primary, "_tan": tan,
        "prefer_dark": bg_dark_default,
    }


STRUCT = {
    "argument": ("var(--serif)", "17px", "1.82", "34em", "44px", "论述/社科"),
    "literary": ("var(--serif)", "18px", "1.95", "30em", "56px", "文学/小说"),
    "history":  ("var(--serif)", "17px", "1.86", "33em", "48px", "历史/传记"),
    "science":  ("var(--serif)", "16.5px", "1.80", "36em", "40px", "科学/技术"),
    "business": ("var(--sans)", "16px", "1.74", "32em", "36px", "商业/方法"),
    "essay":    ("var(--serif)", "18.5px", "1.98", "27em", "64px", "随笔/诗"),
}


def css_block(light, dark, genre, name):
    st = STRUCT.get(genre, STRUCT["argument"])
    L = []
    L.append("/* === DESIGN TOKENS · %s === */" % name)
    L.append("/* 由 palette.py 生成；改设计只改这一段，不要动组件 CSS */")
    L.append(":root{")
    L.append("  --bg:%s; --surface:%s; --ink:%s; --ink-2:%s;"
             % (light["bg"], light["surface"], light["ink"], light["ink2"]))
    L.append("  --primary:%s; --primary-soft:%s; --primary-deep:%s; --tan:%s; --line:%s;"
             % (light["primary"], light["primary_soft"], light["primary_deep"],
                light["tan"], light["line"]))
    L.append("  --seg-1:%s; --seg-2:%s; --seg-3:%s; --seg-4:%s;"
             % tuple(s["hex"] for s in light["seg"]))
    L.append("  --seg-ink-1:%s; --seg-ink-2:%s; --seg-ink-3:%s; --seg-ink-4:%s;"
             % tuple(s["ink"] for s in light["seg"]))
    L.append("  /* 骨架（体裁 %s）：字体/字号/行高/栏宽/模块间距 */" % st[5])
    L.append("  --font-body:%s; --fs-body:%s; --lh-body:%s; --measure:%s; --mod-gap:%s;"
             % (st[0], st[1], st[2], st[3], st[4]))
    L.append("  --grain:%s;" % ("0.035" if genre in ("essay", "literary") else "0"))
    L.append("  --sh-card:0 1px 2px rgba(22,24,29,.05), 0 16px 32px -24px rgba(22,24,29,.6);")
    L.append("  --sh-cover:0 1px 1px rgba(22,24,29,.10), 0 3px 6px rgba(22,24,29,.10), "
             "0 22px 40px -26px rgba(22,24,29,.75);")
    L.append("  color-scheme:light;")
    L.append("}")
    L.append("@media (prefers-color-scheme: dark){")
    L.append("  html:not([data-theme=\"light\"]){")
    L.append("    --bg:%s; --surface:%s; --ink:%s; --ink-2:%s;"
             % (dark["bg"], dark["surface"], dark["ink"], dark["ink2"]))
    L.append("    --primary:%s; --primary-soft:%s; --primary-deep:%s; --tan:%s; --line:%s;"
             % (dark["primary"], dark["primary_soft"], dark["primary_deep"],
                dark["tan"], dark["line"]))
    L.append("    --seg-1:%s; --seg-2:%s; --seg-3:%s; --seg-4:%s;"
             % tuple(s["hex"] for s in dark["seg"]))
    L.append("    --seg-ink-1:%s; --seg-ink-2:%s; --seg-ink-3:%s; --seg-ink-4:%s;"
             % tuple(s["ink"] for s in dark["seg"]))
    L.append("    --sh-card:0 1px 2px rgba(0,0,0,.5), 0 16px 32px -24px rgba(0,0,0,.9);")
    L.append("    --sh-cover:0 2px 4px rgba(0,0,0,.6), 0 22px 40px -26px rgba(0,0,0,1);")
    L.append("    color-scheme:dark;")
    L.append("  }")
    L.append("}")
    L.append("html[data-theme=\"dark\"]{")
    L.append("  --bg:%s; --surface:%s; --ink:%s; --ink-2:%s;"
             % (dark["bg"], dark["surface"], dark["ink"], dark["ink2"]))
    L.append("  --primary:%s; --primary-soft:%s; --primary-deep:%s; --tan:%s; --line:%s;"
             % (dark["primary"], dark["primary_soft"], dark["primary_deep"],
                dark["tan"], dark["line"]))
    L.append("  --seg-1:%s; --seg-2:%s; --seg-3:%s; --seg-4:%s;"
             % tuple(s["hex"] for s in dark["seg"]))
    L.append("  --seg-ink-1:%s; --seg-ink-2:%s; --seg-ink-3:%s; --seg-ink-4:%s;"
             % tuple(s["ink"] for s in dark["seg"]))
    L.append("  --sh-card:0 1px 2px rgba(0,0,0,.5), 0 16px 32px -24px rgba(0,0,0,.9);")
    L.append("  --sh-cover:0 2px 4px rgba(0,0,0,.6), 0 22px 40px -26px rgba(0,0,0,1);")
    L.append("  color-scheme:dark;")
    L.append("}")
    return "\n".join(L)


def report(light, dark):
    out = []
    out.append("对比度实测（AA 正文 4.5:1，AAA 7:1）")
    checks = [
        ("ink   / bg", light["_ink"], light["_bg"], 7.0),
        ("ink-2 / bg", tuple(int(light["ink2"][i:i + 2], 16) for i in (1, 3, 5)), light["_bg"], 4.5),
        ("primary / bg", light["_primary"], light["_bg"], 4.5),
        ("tan / bg（仅装饰）", light["_tan"], light["_bg"], 0),
    ]
    for label, a, b, need in checks:
        c = contrast(a, b)
        flag = "OK" if (need == 0 or c >= need) else "FAIL"
        note = "（只做细线/底纹）" if need == 0 and c < 3 else ""
        out.append("  %-22s %5.2f:1  %s%s" % (label, c, flag, note))
    for i, s in enumerate(light["seg"], 1):
        out.append("  段内字/seg-%d           %5.2f:1  %s"
                   % (i, s["cr_ink"], "OK" if s["cr_ink"] >= 4.5 else "FAIL"))
    out.append("深色模式")
    dbg = tuple(int(dark["bg"][i:i + 2], 16) for i in (1, 3, 5))
    for label, key, need in [("ink / bg", "ink", 7.0), ("ink-2 / bg", "ink2", 4.5),
                             ("primary / bg", "primary", 4.5)]:
        c = contrast(tuple(int(dark[key][i:i + 2], 16) for i in (1, 3, 5)), dbg)
        out.append("  %-22s %5.2f:1  %s" % (label, c, "OK" if c >= need else "FAIL"))
    for i, s in enumerate(dark["seg"], 1):
        out.append("  段内字/seg-%d           %5.2f:1  %s"
                   % (i, s["cr_ink"], "OK" if s["cr_ink"] >= 4.5 else "FAIL"))
    return "\n".join(out)


def parse_temp(s):
    t = {"warm": 50, "light": 60, "intensity": 45}
    if not s:
        return t
    for part in s.replace(" ", "").split(","):
        if not part:
            continue
        k, _, v = part.partition("=")
        if k in t:
            t[k] = max(0, min(100, int(float(v))))
    return t


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cover")
    ap.add_argument("--genre", default="argument", choices=list(STRUCT))
    ap.add_argument("--temperament", default="", help="warm=78,light=62,intensity=45")
    ap.add_argument("--name", default="BookDossier")
    ap.add_argument("--hue", type=float)
    ap.add_argument("--sat", type=float, default=0.45)
    ap.add_argument("--probe", action="store_true", help="只打印封面候选色")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    temp = parse_temp(a.temperament)
    cands = []
    if a.cover:
        cands = extract(a.cover)
        if a.probe:
            print("封面候选色（按 色度×面积 排序）")
            for c in cands:
                print("  %s  H%3.0f S%.2f L%.2f  面积%.1f%%"
                      % (hexs(c["rgb"]), c["h"], c["s"], c["l"], c["area"] * 100))
            return

    if a.hue is not None:
        anchor_h, anchor_s = a.hue, a.sat
        anchor_l = None
        warn = ""
    else:
        pick = pick_anchor(cands, temp["warm"])
        if not pick:
            anchor_h = 30.0 if temp["warm"] >= 50 else 210.0
            anchor_s = a.sat
            anchor_l = None
            warn = ("警告：封面没有抽出可用的强调色（整体过亮 / 过暗 / 偏灰），"
                    "已按气质轴退回 H%.0f。若不合预期，用 --hue 手动指定。" % anchor_h)
        else:
            anchor_h, anchor_s, anchor_l = pick["h"], max(0.20, pick["s"]), pick["l"]
            warn = ""

    light = derive(anchor_h, anchor_s, temp, "light", anchor_l)
    dark = derive(anchor_h, anchor_s, temp, "dark", anchor_l)

    if a.json:
        print(json.dumps({"anchor": {"h": round(anchor_h, 1), "s": round(anchor_s, 2)},
                          "temperament": temp, "light": light, "dark": dark},
                         ensure_ascii=False, indent=2, default=str))
        return

    print("锚色  H%.0f S%.2f   气质 warm=%d light=%d intensity=%d   体裁 %s"
          % (anchor_h, anchor_s, temp["warm"], temp["light"], temp["intensity"], a.genre))
    usable = [c for c in cands if 0.14 <= c["l"] <= 0.70 and c["s"] >= 0.22][:3]
    if usable:
        print("封面可用色：" + "  ".join(
            "%s(H%.0f 面积%.1f%%)" % (hexs(c["rgb"]), c["h"], c["area"] * 100)
            for c in usable))
    if warn:
        print(warn)
    print("深色作为默认？%s" % ("是（书本身暗）" if light["prefer_dark"] else "否，浅色默认"))
    print()
    print(css_block(light, dark, a.genre, a.name))
    print()
    if light["prefer_dark"]:
        print("默认主题：<html lang=\"zh-CN\" data-theme=\"dark\">"
              "（这本书本身暗，深色是主版本，不是深色模式的备选）")
        print()
    print(report(light, dark))


if __name__ == "__main__":
    main()
