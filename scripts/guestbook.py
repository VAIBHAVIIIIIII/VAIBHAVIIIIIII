"""Adds a visitor to the guestbook and redraws assets/guestbook.svg.

Run by .github/workflows/guestbook.yml when someone opens an issue titled "guestbook".
Reads the GitHub username from the VISITOR environment variable. With no VISITOR set, it only redraws.
"""
import base64, html as H, json, os, re, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "guestbook.json")
NAME_OK = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9]|-(?=[A-Za-z0-9])){0,38}")
BG, PANEL, LINE_, INK, DIM, FAINT = "#0f1420", "#161d2c", "#263047", "#eef1f6", "#a3adbf", "#5f6b82"
PINK, BLUE, YELLOW, GREEN, VIOLET, ORANGE, RED = "#ec5a8c", "#4ea3f5", "#f4c430", "#45c46b", "#9b7bf5", "#f88a3c", "#f0605d"
E = H.escape


def wrapw(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]


def tl(x, y, s, n, size, fill, cls="sans", lh=None, anchor=None):
    lh = lh or size * 1.4
    a = f' text-anchor="{anchor}"' if anchor else ""
    return "".join(f'<text x="{x}" y="{y + i*lh:.1f}" class="{cls}" font-size="{size}" fill="{fill}"{a}>{E(l)}</text>' for i, l in enumerate(wrapw(s, n)))


def svg(h, label, body, style=""):
    st = f"<style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>" if style else ""
    return f'<svg viewBox="0 0 960 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{E(label)}">{st}<rect width="960" height="{h}" fill="{BG}"/>{body}</svg>'


def head(y, kicker, a, b, col):
    return (f'<text x="56" y="{y-36}" class="mono" font-size="12" fill="{col}" letter-spacing="3">{kicker}</text>'
            f'<text x="56" y="{y}" class="serif" font-size="40" fill="{INK}">{a} <tspan class="serif-it" fill="{col}">{b}</tspan></text>')



FACES = {"serif": ["VSerif", "iserif", ""], "serif-it": ["VSerifIt", "iserif-it", ""], "sans": ["VSans", "inter400", ""], "sans-b": ["VSansB", "inter600", "font-weight:600;"], "mono": ["VMono", "jbmono", ""]}
FALLBACK = {"serif": "Georgia,serif", "serif-it": "Georgia,serif", "sans": "Helvetica,Arial,sans-serif", "sans-b": "Helvetica,Arial,sans-serif", "mono": "Menlo,Consolas,monospace"}


def fontcss(svg):
    css = ""
    for k, (fam, file, extra) in FACES.items():
        if re.search(rf'class="[^"]*\b{re.escape(k)}\b(?!-)', svg):
            b64 = base64.b64encode(open(os.path.join(ROOT, "scripts", "fonts", file + ".woff2"), "rb").read()).decode()
            css += f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{b64}) format('woff2')}}.{k}{{font-family:{fam},{FALLBACK[k]};{extra}}}"
    return css


def render(data):
    names = [e["user"] for e in data["log"][:3]]
    count = data["count"]
    stamps = []
    for i, n in enumerate(names + ["you?"]):
        x = 56 + i * 212
        rot = [-3, 2, -1.5, 3][i]
        col = [PINK, BLUE, YELLOW, FAINT][i] if n != "you?" else FAINT
        dash = ' stroke-dasharray="5 4"' if n == "you?" else ""
        no = f"NO. {count - i:03d}" if n != "you?" else f"NO. {count + 1:03d}"
        stamps.append(f'<g transform="rotate({rot} {x+95} 92)"><rect x="{x}" y="60" width="190" height="64" rx="4" fill="none" stroke="{col}" stroke-width="2"{dash}/>'
                      f'<text x="{x+16}" y="84" class="mono" font-size="10.5" fill="{col}">VISITED · {no}</text>'
                      f'<text x="{x+16}" y="110" class="mono" font-size="15" fill="{INK}">@{H.escape(n)}</text></g>')
    lead = f"{count} so far" if count else "be the first"
    body = f'<text x="56" y="36" class="mono" font-size="12" fill="{FAINT}">GUESTBOOK · sign it and get stamped · {lead}</text>' + "".join(stamps)
    svg = svg_(150, f"Guestbook: {count} visitors have signed", body)
    svg = svg.replace("<svg ", '<svg width="960" height="150" ', 1)
    svg = re.sub(r"(<svg[^>]*>)", lambda m: m.group(1) + f"<style>{fontcss(svg)}</style>", svg, count=1)
    open(os.path.join(ROOT, "assets", "guestbook.svg"), "w", encoding="utf-8").write(svg)


def svg_(h, label, body):
    return f'<svg viewBox="0 0 960 {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{H.escape(label)}"><rect width="960" height="{h}" fill="{BG}"/>{body}</svg>'


def main():
    data = json.load(open(DATA, encoding="utf-8"))
    user = os.environ.get("VISITOR", "")
    if user:
        if not NAME_OK.fullmatch(user):
            sys.exit(f"ignoring unexpected username {user!r}")
        today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        log = [e for e in data.get("log", []) if e.get("user", "").lower() != user.lower()]
        seen = {u.lower() for u in data.get("visitors", [])} | {e["user"].lower() for e in log}
        keep = {u.lower(): u for u in data.get("visitors", [])}
        keep[user.lower()] = user
        names = sorted(keep.values(), key=str.lower)
        seen.add(user.lower())
        data = {"count": len(seen), "visitors": names, "log": [{"user": user, "date": today}] + log[:49]}
        with open(DATA, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
            f.write("\n")
    render(data)


if __name__ == "__main__":
    main()
