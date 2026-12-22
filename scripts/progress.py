"""Redraws assets/progress.svg: commits by day for the last year, in GitHub's dark and light colours, with the 14 Feb heart.

Run by .github/workflows/progress.yml. Reads the contribution calendar through GitHub's
GraphQL API (GH_TOKEN). Without a token or on any error it leaves the old picture alone.
"""
import base64, html as H, json, os, random, re, sys, urllib.request
import datetime as dt
import theme

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGIN = "VAIBHAVIIIIIII"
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



# ------------------------------------------------------------------ 6. a dated calendar with a heart to fill in
import datetime as dt
HEART = [".XX.XX.X",
         "XXXXXXX.",
         "XXXXXXX.",
         "XXXXXXX.",
         ".XXXXX..",
         "..XXX...",
         "...X...."]   # rows Sun..Sat; 7-wide heart plus a last square on Sun 14 Feb, top right
HW = len(HEART[0])


def calendar(today=dt.date(2026, 12, 22), past_weeks=52, heart_start=dt.date(2026, 12, 27), counts=None):
    this_sun = today - dt.timedelta(days=(today.weekday() + 1) % 7)
    first = this_sun - dt.timedelta(weeks=past_weeks - 1)
    hcol0 = past_weeks + (heart_start - this_sun).days // 7 - 1
    ncols = max(hcol0 + HW, past_weeks)
    if counts is None:   # sample data for the preview
        rr = random.Random(5)
        counts = {}
        d = first
        while d <= today:
            counts[d] = max(0, int(rr.gauss(2, 3))) if rr.random() > .35 else 0
            d += dt.timedelta(days=1)
    heart_days = {}
    for c in range(HW):
        for r in range(7):
            if HEART[r][c] == "X":
                day = heart_start + dt.timedelta(weeks=c, days=r)
                heart_days[day] = True
    X0, Y0, CELL, STEP = 100, 132, 11, 13.5
    LEVEL = ["#1b2436", "#1f4d34", "#2b7a4b", "#3fae67", "#6fe08f"]
    cells, months = [], []
    last_m, last_c = None, -9
    mtot = {}
    for c in range(ncols):
        sun = first + dt.timedelta(weeks=c)
        if sun.month != last_m and c - last_c >= 3:
            months.append((c, sun))
            last_m, last_c = sun.month, c
        for r in range(7):
            day = sun + dt.timedelta(days=r)
            x, y = X0 + c * STEP, Y0 + r * STEP
            n = counts.get(day, 0) if day <= today else 0
            if day <= today:
                mtot[(day.year, day.month)] = mtot.get((day.year, day.month), 0) + n
            if day in heart_days:
                if day <= today and n > 0:
                    cells.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{PINK}"/>')
                else:
                    cells.append(f'<rect class="hb" x="{x+.75}" y="{y+.75}" width="{CELL-1.5}" height="{CELL-1.5}" rx="3" fill="none" stroke="{PINK}" stroke-width="1.5" stroke-dasharray="3 2"/>')
            elif day > today:
                cells.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="none" stroke="#1b2436"/>')
            else:
                lv = 0 if n == 0 else 1 if n < 2 else 2 if n < 4 else 3 if n < 7 else 4
                cells.append(f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="3" fill="{LEVEL[lv]}"/>')
            if day == today:
                cells.append(f'<rect x="{x-2}" y="{y-2}" width="{CELL+4}" height="{CELL+4}" rx="4" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    tcol = past_weeks - 1
    lab = []
    for c, sun in months:
        mt = mtot.get((sun.year, sun.month))
        lab.append(f'<text x="{X0 + c*STEP}" y="{Y0-28}" class="mono" font-size="11.5" fill="{INK}">{sun.strftime("%b")}</text>'
                   + (f'<text x="{X0 + c*STEP}" y="{Y0-12}" class="mono" font-size="10.5" fill="{FAINT}">{mt}</text>' if mt is not None else ""))
    days_lab = "".join(f'<text x="{X0-12}" y="{Y0 + r*STEP + 9}" text-anchor="end" class="mono" font-size="10" fill="{FAINT}">{t}</text>' for r, t in ((1, "Mon"), (3, "Wed"), (5, "Fri")))
    tx = X0 + tcol * STEP + CELL / 2
    hx = X0 + hcol0 * STEP
    marks = (f'<path d="M{tx} {Y0+7*STEP+6} v10" stroke="{INK}"/><text x="{tx+6}" y="{Y0+7*STEP+30}" text-anchor="end" class="mono" font-size="11" fill="{INK}">today · {today.strftime("%d %b")}</text>'
             f'<path d="M{hx} {Y0+7*STEP+6} h{HW*STEP-4}" stroke="{PINK}" stroke-width="1.5"/>'
             f'<text x="{hx + HW*STEP-4}" y="{Y0+7*STEP+48}" text-anchor="end" class="mono" font-size="11" fill="{PINK}">the heart · {min(heart_days).strftime("%d %b")} to {max(heart_days).strftime("%d %b")}</text>')
    # numbers that show progress
    past = {first + dt.timedelta(days=i): counts.get(first + dt.timedelta(days=i), 0) for i in range((today - first).days + 1)}
    total = sum(past.values())
    busiest = max(past, key=lambda d: past[d])
    streak, d = 0, today
    while past.get(d, 0) > 0:
        streak += 1; d -= dt.timedelta(days=1)
    if streak == 0:
        d = today - dt.timedelta(days=1)
        while past.get(d, 0) > 0:
            streak += 1; d -= dt.timedelta(days=1)
    done = sum(1 for day in heart_days if day <= today and counts.get(day, 0) > 0)
    nxt = min((day for day in heart_days if day > today or counts.get(day, 0) == 0), default=None)
    stats = [(str(total), "contributions in the last year", GREEN),
             ((f"{past[busiest]}", f"busiest day, {busiest.strftime('%a %d %b')}", BLUE) if past[busiest] else ("0", "busiest day so far", BLUE)),
             (f"{streak}", "day streak right now", YELLOW),
             (f"{done} / {len(heart_days)}", "heart squares filled", PINK)]
    st = []
    for i, (n_, t, col) in enumerate(stats):
        x = 56 + i * 216
        st.append(f'<text x="{x}" y="{Y0+7*STEP+92}" class="serif" font-size="32" fill="{col}">{n_}</text>'
                  f'<text x="{x}" y="{Y0+7*STEP+114}" class="sans" font-size="13" fill="{DIM}">{t}</text>')
    nxt_line = (f'<text x="56" y="{Y0+7*STEP+150}" class="mono" font-size="12" fill="{FAINT}">next heart square: {nxt.strftime("%A %d %b")} · every dashed square is a day to commit</text>' if nxt else "")
    LX = 904 - (5 * 14 + 36)
    legend = f'<text x="{LX - 6}" y="{58}" text-anchor="end" class="mono" font-size="10.5" fill="{FAINT}">less</text>'
    lg = "".join(f'<rect x="{LX + i*14}" y="48" width="11" height="11" rx="2" fill="{c}"/>' for i, c in enumerate(LEVEL))
    lg += f'<text x="{LX + 5*14 + 4}" y="58" class="mono" font-size="10.5" fill="{FAINT}">more</text>'
    lg += f'<rect x="{LX + 5*14 - 24}" y="66" width="11" height="11" rx="2" fill="none" stroke="{PINK}" stroke-dasharray="3 2"/><text x="{LX + 5*14 - 30}" y="76" text-anchor="end" class="mono" font-size="10.5" fill="{FAINT}">heart day</text>'
    style = ".hb{animation:beat 1.6s ease-in-out infinite}@keyframes beat{0%,100%{stroke-opacity:.45}15%{stroke-opacity:1}30%{stroke-opacity:.6}45%{stroke-opacity:1}}"
    h = Y0 + 7 * STEP + 172
    body = (head(64, "PROGRESS", "every day, on a", "calendar", ORANGE) + "".join(lab) + days_lab + legend + lg + "".join(cells) + marks + "".join(st) + nxt_line)
    return svg(h, f"My contributions by day for the last year, with a heart planned to finish on 14 Feb: {done} of {len(heart_days)} squares filled", body, style)



FACES = {"serif": ["VSerif", "iserif", ""], "serif-it": ["VSerifIt", "iserif-it", ""], "sans": ["VSans", "inter400", ""], "sans-b": ["VSansB", "inter600", "font-weight:600;"], "mono": ["VMono", "jbmono", ""]}
FALLBACK = {"serif": "Georgia,serif", "serif-it": "Georgia,serif", "sans": "Helvetica,Arial,sans-serif", "sans-b": "Helvetica,Arial,sans-serif", "mono": "Menlo,Consolas,monospace"}


def fontcss(svg):
    css = ""
    for k, (fam, file, extra) in FACES.items():
        if re.search(rf'class="[^"]*\b{re.escape(k)}\b(?!-)', svg):
            b64 = base64.b64encode(open(os.path.join(ROOT, "scripts", "fonts", file + ".woff2"), "rb").read()).decode()
            css += f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{b64}) format('woff2')}}.{k}{{font-family:{fam},{FALLBACK[k]};{extra}}}"
    return css


def fetch(token, start, end):
    q = """query($login:String!,$from:DateTime!,$to:DateTime!){user(login:$login){contributionsCollection(from:$from,to:$to){
      contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}"""
    body = json.dumps({"query": q, "variables": {"login": LOGIN, "from": f"{start}T00:00:00Z", "to": f"{end}T23:59:59Z"}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body,
                                 headers={"Authorization": f"bearer {token}", "Content-Type": "application/json", "User-Agent": "profile-progress"})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {dt.date.fromisoformat(d["date"]): d["contributionCount"] for w in weeks for d in w["contributionDays"]}


def main():
    today = dt.datetime.now(dt.timezone.utc).date()
    this_sun = today - dt.timedelta(days=(today.weekday() + 1) % 7)
    first = this_sun - dt.timedelta(weeks=51)
    token = os.environ.get("GH_TOKEN", "")
    if not token:
        sys.exit("no GH_TOKEN; leaving assets/progress.svg as it is")
    try:
        counts = fetch(token, first, today)
    except Exception as e:
        sys.exit(f"could not read the contribution calendar ({e}); leaving the old picture")
    svg = calendar(today=today, counts=counts)
    h = re.search(r'viewBox="0 0 960 ([\d.]+)"', svg).group(1)
    svg = svg.replace("<svg ", f'<svg width="960" height="{h}" ', 1).replace("<style>", "<style>" + fontcss(svg), 1)
    theme.write_both(svg, os.path.join(ROOT, "assets", "progress.svg"))
    print("progress.svg and progress-light.svg redrawn for", today)


if __name__ == "__main__":
    main()
