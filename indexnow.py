"""Submit all sitemap URLs to IndexNow (Bing, Yandex, Seznam, Naver share submissions). Run after deploy."""
import json, pathlib, re, urllib.request
ROOT = pathlib.Path(__file__).parent
key = (ROOT / "assets" / "indexnow-key.txt").read_text().strip()
urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "docs" / "sitemap.xml").read_text(encoding="utf-8"))
body = json.dumps({"host": "masonmadaras.github.io", "key": key,
                   "keyLocation": f"https://masonmadaras.github.io/solobizkit/{key}.txt", "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
try:
    with urllib.request.urlopen(req, timeout=30) as r: print("IndexNow", r.status, len(urls), "urls")
except urllib.error.HTTPError as e: print("IndexNow error", e.code, e.read()[:200])
