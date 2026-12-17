"""One building per UTC day, counting default-branch commits across six public projects."""
from collections import Counter
from datetime import datetime, timezone, timedelta
from pathlib import Path
import json, urllib.request

repos = ["Qrafted","Out-of-Core-Query-engine","OpportunityDesk","churn-prediction","excel-update","jolly-plant"]

def collect(start):
    for name in repos:
        page = 1
        while True:
            url = f'https://api.github.com/repos/VAIBHAVIIIIIII/{name}/commits?since={start}T00:00:00Z&per_page=100&page={page}'
            with urllib.request.urlopen(url, timeout=20) as res:
                batch = json.load(res)
            for row in batch:
                yield row['commit']['committer']['date'][:10]
            if len(batch) < 100:
                break
            page += 1

def skyline(today, dates):
    days = [today - timedelta(days=i) for i in reversed(range(28))]
    values = [Counter(dates)[str(d)] for d in days]
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="355" viewBox="0 0 1120 355">',
        '<style>text{font:25px monospace;fill:#121219}@media(prefers-reduced-motion:no-preference){.light{animation:lit 2s infinite alternate}.plane{animation:across 12s linear infinite}@keyframes lit{to{opacity:.25}}@keyframes across{from{transform:translateX(-150px)}to{transform:translateX(1130px)}}}</style>',
        '<rect width="1120" height="355" fill="#fffcf6"/>',
        '<text x="40" y="61" style="font:bold italic 51px Georgia,serif">my commit skyline</text>',
        f'<text x="1074" y="55" text-anchor="end">{sum(values)} commits / 6 projects / 28 days</text>',
        '<g class="plane" stroke="#1933f9" stroke-width="3" fill="none"><path d="M0 114h59m7-10 67-17-29 38-13-14 42-24-51 23Z"/></g>']
    for i,n in enumerate(values):
        x = 42 + 37*i
        y = 272 - min(n,12)*10
        if n:
            parts.append(f'<path d="M{x} 286V{y}h32V286" fill="#1933f9"/><text x="{x+16}" y="{y-10}" text-anchor="middle">{n}</text>')
            for j in range(min(n,12)):
                parts.append(f'<path class="light" style="animation-delay:-{(i+j)%7*.3}s" d="M{x+5} {y+9+j*10}h7m5 0h7" stroke="#fffcf6" stroke-width="4"/>')
        else:
            parts.append(f'<path d="M{x} 286v-{6+i%4*4}h31V286" fill="#dfe3ff"/>')
        if i in (0,7,14,21,27):
            parts.append(f'<text x="{max(83,min(1030,x+16))}" y="329" text-anchor="middle">{days[i]:%d %b}</text>')
    return ''.join(parts) + '<path d="M38 286H1082" stroke="#141414" stroke-width="3"/></svg>'

if __name__ == '__main__':
    now = datetime.now(timezone.utc).date()
    Path('assets/skyline.svg').write_text(skyline(now, list(collect(now-timedelta(days=27)))))
