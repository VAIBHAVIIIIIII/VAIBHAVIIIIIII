"""Recolours a profile picture to sit on GitHub's own page, in dark or light mode.

Every picture is drawn once in the base palette below, then mapped to GitHub's colours.
The full-width background is dropped, so the page itself shows through and nothing looks boxed in.
"""
import re

DARK = {
    "#0f1420": "#0d1117", "#161d2c": "#161b22", "#263047": "#30363d", "#eef1f6": "#e6edf3",
    "#a3adbf": "#9198a1", "#5f6b82": "#6e7681", "#1d2638": "#21262d", "#2a3550": "#30363d",
    "#17223a": "#121d2f",
    # GitHub's own contribution greens
    "#1b2436": "#161b22", "#1f4d34": "#0e4429", "#2b7a4b": "#006d32", "#3fae67": "#26a641", "#6fe08f": "#39d353",
}
LIGHT = {
    "#0f1420": "#ffffff", "#161d2c": "#f6f8fa", "#263047": "#d0d7de", "#eef1f6": "#1f2328",
    "#a3adbf": "#59636e", "#5f6b82": "#818b98", "#1d2638": "#eaeef2", "#2a3550": "#d0d7de",
    "#17223a": "#ddf4ff", "#3a1d24": "#ffebe9", "#ffb3b0": "#82071e", "#173a26": "#dafbe1",
    "#a8f0c0": "#116329", "#2a6a42": "#aceebb",
    "#1b2436": "#ebedf0", "#1f4d34": "#9be9a8", "#2b7a4b": "#40c463", "#3fae67": "#30a14e", "#6fe08f": "#216e39",
    # accents, deepened so they read on white
    "#ec5a8c": "#d6336c", "#4ea3f5": "#0969da", "#f4c430": "#9a6700", "#45c46b": "#1a7f37",
    "#9b7bf5": "#8250df", "#f88a3c": "#bc4c00", "#f0605d": "#cf222e",
}
BACKDROP = re.compile(r'<rect width="960" height="[\d.]+" fill="#0f1420"/>')


def apply(svg, mode):
    m = DARK if mode == "dark" else LIGHT
    svg = BACKDROP.sub("", svg, count=1)
    return re.sub(r"#[0-9a-fA-F]{6}\b", lambda c: m.get(c.group(0).lower(), c.group(0)), svg)


def write_both(svg, path):
    """Writes path (dark) and path with -light before .svg."""
    open(path, "w", encoding="utf-8").write(apply(svg, "dark"))
    open(path[:-4] + "-light.svg", "w", encoding="utf-8").write(apply(svg, "light"))
