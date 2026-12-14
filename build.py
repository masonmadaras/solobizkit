"""Static site builder. Each file in src/ starts with:
<!-- title: Page title -->
<!-- description: Meta description -->
then the body HTML. Output goes to docs/ (served by GitHub Pages)."""
import re, shutil, pathlib, datetime
ROOT = pathlib.Path(__file__).parent
SRC, OUT = ROOT / "src", ROOT / "docs"
BASE_URL = "https://masonmadaras.github.io/solobizkit"

LAYOUT = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{description}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{description}">
<link rel="stylesheet" href="{rel}assets/style.css"><script src="{rel}assets/site.js"></script>
</head><body>
<header class="top"><div class="wrap"><a class="brand" href="{rel}index.html">SoloBizKit</a>
<nav><a href="{rel}invoice-generator.html">Invoice Generator</a><a href="{rel}rate-calculator.html">Rate Calculator</a><a href="{rel}tax-set-aside.html">Tax Set-Aside</a><a href="{rel}debt-payoff-calculator.html">Debt Payoff</a><a href="{rel}guides/index.html">Guides</a></nav></div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap">© <span id="year"></span> SoloBizKit · Free tools for freelancers · Calculators are estimates, not financial or tax advice. · Some links may be affiliate links.</div></footer>
</body></html>
"""

def meta(text, key):
    m = re.search(rf"<!--\s*{key}:\s*(.*?)\s*-->", text)
    return m.group(1) if m else ""

def build():
    if OUT.exists(): shutil.rmtree(OUT)
    shutil.copytree(ROOT / "assets", OUT / "assets")
    urls = []
    for f in sorted(SRC.rglob("*.html")):
        rel_path = f.relative_to(SRC)
        text = f.read_text(encoding="utf-8")
        body = re.sub(r"<!--\s*(title|description):.*?-->\s*", "", text)
        depth = len(rel_path.parts) - 1
        url = f"{BASE_URL}/{rel_path.as_posix()}".replace("/index.html", "/")
        html = LAYOUT.format(title=meta(text, "title"), description=meta(text, "description"),
                             url=url, rel="../" * depth, body=body)
        dest = OUT / rel_path; dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(html, encoding="utf-8"); urls.append(url)
    today = datetime.date.today().isoformat()
    sm = "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    key = (ROOT / "assets" / "indexnow-key.txt").read_text().strip()
    (OUT / f"{key}.txt").write_text(key)  # IndexNow ownership proof
    print(f"built {len(urls)} pages -> {OUT}")

if __name__ == "__main__":
    build()
