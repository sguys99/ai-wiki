"""해설 도식의 구조별 레이아웃. 예시 입력이 여러 개면 한 SVG에 모두 담는다."""

import html
import math


def text(x, y, value, size=18, color="ink", weight=600, anchor="middle"):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" font-weight="{weight}" '
            f'fill="var(--{color})" text-anchor="{anchor}">{html.escape(value)}</text>')


def path(d, color="var(--line)", width=1.5, fill="none", dashed=False):
    dash = ' stroke-dasharray="4 5"' if dashed else ""
    return f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{dash}/>'


def dot(x, y, r, fill, stroke="none", width=1):
    return (f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{width}"/>')


ACCENT, LINE, INK, SUB, PAPER, SOFT, WASH = (
    f"var(--{key})" for key in ("accent", "line", "ink", "muted", "paper", "soft", "wash")
)


def arrow(x, y, end, color=SUB):
    return path(f"M{x:g} {y:g}H{end:g}m-6 -4 6 4 -6 4", color, 1.7)


def unet():
    shapes = [path("M-92 -40V-58H92V-40M-61 -24V-43H61V-24", LINE, 1.3, dashed=True)]
    for i in range(7):
        level = min(i, 6-i)
        x, y, h = -101+i*31, -39+level*16, 86-level*20
        fill = ACCENT if i == 4 else LINE if not level else SUB
        shapes += [path(f"M{x} {y}l12 4v{h}l-12 -4Z", fill, 1, fill),
                   path(f"M{x+12} {y+4}l6 -6v{h}l-6 6Z", fill, 1, SOFT),
                   path(f"M{x} {y}l6 -6 12 4 -6 6Z", fill, 1, SOFT)]
        if i < 6:
            shapes.append(path(f"M{x+20} 16h9", LINE))
    return "".join(shapes)


def pair(parallel):
    edges = (path("M0 -40v7M-36 -20V-33h72v13", ACCENT, 1.8) + dot(0, -40, 3, ACCENT)
             if parallel else arrow(-17, 0, 17))
    return edges + "".join(dot(x, 0, 15, SOFT, LINE) + text(x, 6, name)
                           for x, name in ((-36, "A"), (36, "B")))


# 도형의 중심은 (0, 0). 연결선과 겹치지 않게 각 도형의 반폭을 함께 둔다.
ICONS = {
    "unet": (104, unet()),
    "noise": (35, "".join(dot(i % 12*6-33, i//12*6-33, .7+v/60, SUB if v < 62 else INK)
                          for i in range(144) for v in [(i*71+i*i*13) % 101])),
    "image": (38, path("M-38 -42h76v84h-76Z", "none", 0, "#20354e")
              + dot(12, -21, 11, "#b6eee4")
              + path("M-38 11 -15 -16 9 9 26 -4 38 10V42H-38Z", "none", 0, "#619caa")
              + path("M-38 28 -19 7 -3 18 17 -2 38 19V42H-38Z", "none", 0, "#347077")
              + path("M-38 20 -21 24 -8 19 8 24 38 9V42H-38Z", "none", 0, "#14373f")),
    "decoder": (20, path("M-19 -17 19 -39V39L-19 17Z", LINE, 1.3, SOFT)
                + "".join(path(f"M{-12+i*8} {-17-i*5}v{34+i*10}", LINE, 1) for i in range(4))),
    "layers": (36, "".join(path(f"M-36 {y}l36 -16 36 16 -36 16Z", SUB, 1.4, SOFT)
                           for y in [18, 0, -18])),
    "document": (36, path("M-27 -38h63v74h-63Z", LINE, 1, SOFT)
                 + path("M-35 -46h63v74h-63Z", LINE, 1, PAPER)
                 + path("M-23 -29h39M-23 -19h28M-23 -9h35M-23 1h23M-23 11h31", SUB)),
    "plan": (40, path("M-28 -33h54v65h-54Z", LINE, 1.3, SOFT)
             + path("M-17 -20h30M-17 -11h22M-17 -2h27M-17 7h16", SUB)
             + path("M12 23l-9 3 2-9 28-34 7 6Z", SUB, 1.4, PAPER)
             + path("M5 17l7 6M30 -13l7 6", SUB)),
    "review": (36, dot(-8, -8, 26, SOFT, SUB, 2)
               + path("M11 11l19 19", SUB, 5) + path("M-22 -15h28M-22 -8h21M-22 -1h24", ACCENT, 2)),
    "serial": (51, pair(False)),
    "parallel": (51, pair(True)),
}
ICONS["encoder"] = (20, '<g transform="scale(-1 1)">' + ICONS["decoder"][1] + '</g>')


def icon(name, x, y, scale=1):
    return f'<g transform="translate({x:g} {y:g}) scale({scale:g})">{ICONS[name][1]}</g>'


def architecture(spec):
    nodes, side = spec["components"], spec["input"]
    widths = [max(ICONS[n["icon"]][0], 41) for n in nodes]
    gap = (532 - 2*sum(widths)) / (len(nodes)-1)
    if gap < 24:
        raise ValueError("구성 요소가 너무 넓어 화살표를 그릴 수 없음")
    x = 14
    parts = []
    for i, (node, w) in enumerate(zip(nodes, widths), 1):
        if i > 1:
            parts.append(arrow(x-gap+5, 151, x-5))
        center = x+w
        parts += [icon(node["icon"], center, 151), text(center, 233, node["label"])]
        if i == side["to"]:
            target = center + (29 if node["icon"] == "unet" else 0)
            bottom = 134 if node["icon"] == "unet" else 99
            anchor = "start" if target < 320 else "end"
            offset = 10 if anchor == "start" else -10
            direction = 1 if target >= 224 else -1
            parts += [text(target-direction*152, 35, side["label"], 19),
                      path(f"M{target-direction*82:g} 28h{direction*19}m{-direction*5} -4 {direction*5} 4 {-direction*5} 4", ACCENT),
                      text(target, 35, side["via"], 19, "accent"),
                      path(f"M{target:g} 48V{bottom}m-4 -6 4 6 4 -6", ACCENT, 1.7),
                      text(target+offset, 79, side["link"], 17, "accent", 550, anchor)]
        x += 2*w+gap
    return 256, [(spec["summary"], "".join(parts))]


def process_tree(spec):
    groups = spec["groups"]
    height = 76+49*sum(len(g["items"]) for g in groups)
    frames = []
    for query in spec["queries"]:
        mid = height//2
        parts = [text(280, 33, query["label"], 20), icon(spec["icon"], 61, mid),
                 text(61, mid+63, spec["root"])]
        row = 0
        for group in groups:
            size = len(group["items"])
            y = 72 + 49*(row+(size-1)/2)
            hit = query["to"] in group["items"]
            color = ACCENT if hit else LINE
            parts += [path(f"M117 {mid}C152 {mid} 146 {y} 178 {y}", color, 2.5 if hit else 1.3,
                           dashed=not hit), dot(178, y, 5 if hit else 3, color),
                      text(241, y+6, group["label"], 18, "accent" if hit else "muted", 700 if hit else 450)]
            for item in group["items"]:
                end = 72+49*row
                active = item == query["to"]
                color = ACCENT if active else LINE
                parts += [path(f"M300 {y}C343 {y} 340 {end} 375 {end}", color,
                               2.5 if active else 1.3, dashed=not active),
                          dot(375, end, 5 if active else 3, color),
                          text(393, end+6, item, 18, "accent" if active else "muted",
                               700 if active else 450, "start")]
                if active:
                    parts.append(path(f"M393 {end+14}h144", ACCENT))
                    description = f'{query["label"]} {group["label"]} → {item}'
                row += 1
        frames.append((description, "".join(parts)))
    return height, frames


def interaction(spec):
    actors = spec["actors"]
    positions = [80, 280, 480] if len(actors) == 3 else [143, 417]
    loop = spec["feedback"]
    end = positions[loop["to"]-1]
    start = positions[-1]
    frames = []
    for state in [None, spec.get("revision")]:
        parts = []
        for i, (actor, x) in enumerate(zip(actors, positions)):
            visual = state if state and x == end else actor
            parts += [text(x, 38, actor["label"], 20, weight=700), icon(visual["icon"], x, 103),
                      text(x, 167, visual["detail"], 18, "accent" if visual is state else "muted", 500)]
            if i:
                prev = positions[i-1]
                parts += [arrow(prev+59, 103, x-59),
                          text((prev+x)/2, 88, spec["messages"][i-1], 17, "muted")]
        parts += [path(f"M{start} 182v20q0 16 -16 16H{end+16}q-16 0 -16 -16V182m-5 7 5-7 5 7", ACCENT, 2),
                  text((start+end)/2, 248, loop["label"], 18, "accent", 680)]
        frames.append(((state or actors[loop["to"]-1])["detail"], "".join(parts)))
        if "revision" not in spec:
            break
    return 270, frames


def cell(points, site):
    """수직 이등분선으로 잘라 주어진 점의 Voronoi 영역을 구한다."""
    polygon = [(0, 0), (224, 0), (224, 168), (0, 168)]
    for other in points:
        if other == site:
            continue

        def side(p):
            return sum((x-a)**2-(x-b)**2 for x, a, b in zip(p, site, other))

        clipped = []
        for a, b in zip(polygon, polygon[1:] + polygon[:1]):
            da, db = side(a), side(b)
            if da <= 0:
                clipped.append(a)
            if (da <= 0) != (db <= 0):
                clipped.append(tuple(v + (w-v)*da/(da-db) for v, w in zip(a, b)))
        polygon = clipped
    return "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in polygon) + "Z"


def comparison(spec):
    """같은 좌표의 두 분할 또는 같은 방향의 두 처리 경로를 비교한다."""
    frames = []
    for sample in spec.get("samples", [None]):
        parts = []
        descriptions = []
        for method, x in zip(spec["methods"], (139, 421)):
            parts.append(text(x, 34, method["label"], 20, weight=700))
            if sample is None:
                for i, node in enumerate(method["stages"]):
                    y = 88+i*98
                    parts += [icon(node["icon"], x-70, y, .67), text(x+38, y+6, node["label"], 18)]
                    if i:
                        parts.append(path(f"M{x-70} {y-60}v21m-4 -5 4 5 4 -5", SUB))
                continue
            points = method["points"]
            target = min(points, key=lambda p: math.dist(p, sample))
            descriptions.append(f'{method["label"]} {target}')
            parts.append(f'<g transform="translate({x-112} 51)">')
            for p in points:
                parts.append(path(cell(points, p), LINE, .85, WASH if p == target else SOFT))
            parts.extend(dot(*p, 3.2, SUB) for p in points)
            length = math.dist(target, sample)
            if length >= 17:
                angle = math.degrees(math.atan2(target[1]-sample[1], target[0]-sample[0]))
                parts += [f'<g transform="translate({sample[0]} {sample[1]}) rotate({angle:.3f})">',
                          arrow(0, 0, length-6, ACCENT), "</g>"]
            parts += [dot(*target, 5.5, ACCENT), dot(*sample, 4.8, PAPER, INK, 2), "</g>"]
        if sample is None:
            n = max(len(m["stages"]) for m in spec["methods"])
            return 46+98*n, [(spec["summary"], "".join(parts))]
        parts += [dot(178, 248, 4.8, PAPER, INK, 2), text(217, 254, "입력점", 17, "muted"),
                  dot(300, 248, 5.5, ACCENT), text(348, 254, "선택한 점", 17, "muted")]
        frames.append((f'입력 {sample}, ' + ', '.join(descriptions), "".join(parts)))
    return 274, frames


LAYOUTS = {
    "architecture": architecture,
    "process": process_tree,
    "comparison": comparison,
    "interaction": interaction,
}
