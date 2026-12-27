"""Academy'nin deneme kopyası: siteyi bir alt klasörde (ör. raw.githack.com) açılabilir hâle getirir. Canlıya gitmez.
deneme.py CIKTI KOK_YOLU SAYFA_ON_EKI...   ör. deneme.py /tmp/d /larxxfx/web-vitrudio-site/SHA journal toolbox"""
import os, re, shutil, sys
from kabuk import AKOK, AKADEMI
C, KOKY, *ON = sys.argv[1:]
KLASOR = ["dergi", "dolap", "font", "img/dergi", "img/dolap", "img/evren", "img/v2", "img/v3", "journal", "toolbox"]
for d in KLASOR:
    if os.path.isdir(f"{AKOK}/{d}"): shutil.copytree(f"{AKOK}/{d}", f"{C}/{d}", dirs_exist_ok=True)
for f in os.listdir(AKOK):
    if os.path.isfile(f"{AKOK}/{f}") and f.endswith((".css", ".js", ".png")) or f in ("journal.html", "toolbox.html"): shutil.copy(f"{AKOK}/{f}", C)
shutil.copy(f"{AKOK}/img/logo.webp", f"{C}/img/")
def html(s):
    s = re.sub(r'(href|src|srcset)="/([^"]*)"', lambda m: f'{m[1]}="' + re.sub(r'(^|, )/', rf'\1{KOKY}/', "/" + m[2]) + '"', s)
    s = re.sub(rf'href="({re.escape(KOKY)}/(?:journal|toolbox)(?:/[\w-]+)?)"', r'href="\1.html"', s)
    return s.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
for d, _, F in os.walk(C):
    if ".git" in d: continue
    for f in F:
        p = os.path.join(d, f)
        if f.endswith(".html"): s = html(open(p, encoding="utf-8").read())
        elif f.endswith(".css"): s = re.sub(r'url\((["\']?)/', rf'url(\1{KOKY}/', open(p, encoding="utf-8").read())
        elif f in ("dergi.js", "dolap.js"): s = open(p, encoding="utf-8").read().replace('KOK = "", UZ = ""', f'KOK = "{KOKY}", UZ = ".html"')
        else: continue
        open(p, "w", encoding="utf-8").write(s)
