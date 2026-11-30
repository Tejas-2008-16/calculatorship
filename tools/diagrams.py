#!/usr/bin/env python3
"""Reusable accessible inline SVG diagram helper for Calculatorship.

Supports:
  - growth_curve(title, points, caption, y_label="")
  - stacked_bar(title, rows, caption)
  - comparison_bars(title, items, caption)
  - slab_ladder(title, slabs, caption)
  - timeline(title, events, caption)
  - flow(title, steps, caption)

All colours reference css/style.css tokens (--chart-1, --chart-2, --chart-3, --chart-track,
--text-primary, --text-secondary, --bg-band, --border-soft). No inline style="" needed
when wrapped with .editorial-chart in css/style.css.
"""

import html


def _wrap_figure(title: str, desc: str, inner_svg: str, caption: str, width: int = 600, height: int = 240) -> str:
    return (
        f'<figure class="editorial-chart">\n'
        f'<svg aria-label="{html.escape(title)}" role="img" viewBox="0 0 {width} {height}">\n'
        f'<title>{html.escape(title)}</title>\n'
        f'<desc>{html.escape(desc)}</desc>\n'
        f'{inner_svg}\n'
        f'</svg>\n'
        f'<figcaption>{html.escape(caption)}</figcaption>\n'
        f'</figure>'
    )


def comparison_bars(title: str, items: list, caption: str, desc: str = "") -> str:
    """items: list of (label, numeric_value, formatted_value, color_token)"""
    max_val = max((x[1] for x in items), default=1) or 1
    h = 46 + len(items) * 42 + 10
    parts = [
        f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="13" font-weight="700" x="8" y="22">{html.escape(title)}</text>'
    ]
    for i, (label, val, val_str, color) in enumerate(items):
        y = 38 + i * 42
        bar_w = max(10, int((val / max_val) * 240)) if val > 0 else 6
        parts.append(f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="12" font-weight="600" x="8" y="{y + 14}">{html.escape(label)}</text>')
        parts.append(f'<rect fill="var(--chart-track)" height="18" opacity="0.45" rx="4" width="240" x="215" y="{y}"/>')
        parts.append(f'<rect fill="{color}" height="18" rx="4" width="{bar_w}" x="215" y="{y}"/>')
        parts.append(f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="12" font-weight="700" x="465" y="{y + 14}">{html.escape(val_str)}</text>')
    return _wrap_figure(title, desc or caption, "\n".join(parts), caption, 600, h)


def stacked_bar(title: str, rows: list, caption: str, desc: str = "") -> str:
    """rows: list of (label, base_val, gain_val, total_str)"""
    max_val = max((r[1] + r[2] for r in rows), default=1) or 1
    h = 64 + len(rows) * 42 + 10
    parts = [
        f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="13" font-weight="700" x="8" y="22">{html.escape(title)}</text>',
        '<rect fill="var(--chart-track)" height="10" rx="2" width="12" x="8" y="34"/>',
        '<text fill="var(--text-secondary)" font-family="var(--font-sans)" font-size="11" x="26" y="43">Invested</text>',
        '<rect fill="var(--chart-1)" height="10" rx="2" width="12" x="92" y="34"/>',
        '<text fill="var(--text-secondary)" font-family="var(--font-sans)" font-size="11" x="110" y="43">Gains / Savings</text>',
    ]
    for i, (label, base_v, gain_v, total_str) in enumerate(rows):
        y = 58 + i * 42
        tot = base_v + gain_v
        w_tot = max(12, int((tot / max_val) * 260))
        w_base = max(4, int((base_v / tot) * w_tot)) if tot > 0 else 0
        w_gain = max(0, w_tot - w_base)
        parts.append(f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="12" font-weight="600" x="8" y="{y + 14}">{html.escape(label)}</text>')
        parts.append(f'<rect fill="var(--chart-track)" height="18" rx="3" width="{w_base}" x="195" y="{y}"/>')
        if w_gain > 0:
            parts.append(f'<rect fill="var(--chart-1)" height="18" rx="3" width="{w_gain}" x="{195 + w_base}" y="{y}"/>')
        parts.append(f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="12" font-weight="700" x="{203 + w_tot}" y="{y + 14}">{html.escape(total_str)}</text>')
    return _wrap_figure(title, desc or caption, "\n".join(parts), caption, 600, h)


def growth_curve(title: str, points: list, caption: str, desc: str = "") -> str:
    """points: list of (x_label, numeric_val, formatted_val) >= 2 points"""
    h = 220
    pad_l, pad_r, pad_t, pad_b = 54, 24, 40, 36
    plot_w = 600 - pad_l - pad_r
    plot_h = h - pad_t - pad_b
    max_y = max((p[1] for p in points), default=1) or 1
    n = len(points)
    coords = []
    for i, (_, val, _) in enumerate(points):
        px = pad_l + (i * plot_w / max(1, n - 1))
        py = pad_t + plot_h - (val / max_y) * plot_h
        coords.append((px, py))

    parts = [
        f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="13" font-weight="700" x="8" y="22">{html.escape(title)}</text>',
        f'<line stroke="var(--border-medium)" stroke-width="1" x1="{pad_l}" x2="{600 - pad_r}" y1="{pad_t + plot_h}" y2="{pad_t + plot_h}"/>',
        f'<line stroke="var(--border-soft)" stroke-dasharray="3 3" stroke-width="1" x1="{pad_l}" x2="{600 - pad_r}" y1="{pad_t}" y2="{pad_t}"/>',
    ]
    poly_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)
    parts.append(f'<polyline fill="none" stroke="var(--chart-1)" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" points="{poly_pts}"/>')
    for i, ((px, py), (xl, _, fv)) in enumerate(zip(coords, points)):
        parts.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" fill="var(--chart-1)" r="4.5"/>')
        parts.append(f'<text fill="var(--text-secondary)" font-family="var(--font-sans)" font-size="11" text-anchor="middle" x="{px:.1f}" y="{h - 12}">{html.escape(xl)}</text>')
        if i in (0, n // 2, n - 1):
            anchor = "end" if i == n - 1 else ("start" if i == 0 else "middle")
            parts.append(f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="11" font-weight="700" text-anchor="{anchor}" x="{px:.1f}" y="{max(34, py - 10):.1f}">{html.escape(fv)}</text>')
    return _wrap_figure(title, desc or caption, "\n".join(parts), caption, 600, h)


def slab_ladder(title: str, slabs: list, caption: str, desc: str = "") -> str:
    """slabs: list of (bracket_label, rate_pct, rate_str)"""
    items = [(lbl, pct, rstr, "var(--chart-1)" if pct <= 15 else "var(--chart-2)") for lbl, pct, rstr in slabs]
    return comparison_bars(title, items, caption, desc)


def timeline(title: str, events: list, caption: str, desc: str = "") -> str:
    """events: list of (step_label, detail_label) up to 5 items"""
    n = max(1, len(events))
    h = 136
    parts = [
        f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="13" font-weight="700" x="8" y="22">{html.escape(title)}</text>',
        '<line stroke="var(--border-medium)" stroke-width="2" x1="56" x2="544" y1="64" y2="64"/>',
    ]
    for i, (step_lbl, det_lbl) in enumerate(events):
        cx = 56 + (i * 488 / max(1, n - 1)) if n > 1 else 300
        parts.append(f'<circle cx="{cx:.1f}" cy="64" fill="var(--chart-1)" r="8"/>')
        parts.append(f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="12" font-weight="700" text-anchor="middle" x="{cx:.1f}" y="46">{html.escape(step_lbl)}</text>')
        parts.append(f'<text fill="var(--text-secondary)" font-family="var(--font-sans)" font-size="11" text-anchor="middle" x="{cx:.1f}" y="94">{html.escape(det_lbl)}</text>')
    return _wrap_figure(title, desc or caption, "\n".join(parts), caption, 600, h)


def flow(title: str, steps: list, caption: str, desc: str = "") -> str:
    """steps: list of 3-4 short step strings"""
    n = max(1, len(steps))
    h = 112
    box_w = int((560 - (n - 1) * 18) / n)
    parts = [
        f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="13" font-weight="700" x="8" y="22">{html.escape(title)}</text>'
    ]
    for i, st in enumerate(steps):
        x = 12 + i * (box_w + 18)
        parts.append(f'<rect fill="var(--bg-surface)" stroke="var(--chart-1)" stroke-width="1.5" height="48" rx="6" width="{box_w}" x="{x}" y="42"/>')
        parts.append(f'<text fill="var(--text-primary)" font-family="var(--font-sans)" font-size="11" font-weight="600" text-anchor="middle" x="{x + box_w / 2:.1f}" y="70">{html.escape(st)}</text>')
        if i < n - 1:
            ax = x + box_w + 3
            parts.append(f'<text fill="var(--chart-2)" font-family="var(--font-sans)" font-size="14" font-weight="700" x="{ax}" y="71">→</text>')
    return _wrap_figure(title, desc or caption, "\n".join(parts), caption, 600, h)
