"""Report internal links and images in public/ that point to missing files.

    python tools/check_links.py            # checks public/
"""
import os, re, sys, urllib.parse

root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "public")
bad = {}
for dp, _, fs in os.walk(root):
    for f in fs:
        if not f.endswith(".html"):
            continue
        p = os.path.join(dp, f)
        t = open(p, encoding="utf-8").read()
        base = "/" + os.path.relpath(dp, root).replace("\\", "/").strip(".") + "/"
        for l in re.findall(r'(?:href|src)="([^"]+)"', t):
            if re.match(r"(https?:|mailto:|tel:|#|javascript:|data:|//)", l):
                continue
            u = urllib.parse.unquote(urllib.parse.urljoin(base.replace("//", "/"), l).split("#")[0].split("?")[0])
            fp = os.path.join(root, u.lstrip("/"))
            if os.path.isdir(fp) or not os.path.splitext(fp)[1]:
                fp = os.path.join(fp, "index.html")
            if not os.path.exists(fp):
                bad.setdefault(u, set()).add(os.path.relpath(p, root))
# url() references inside CSS
for dp, _, fs in os.walk(root):
    for f in fs:
        if f.endswith(".css"):
            for u in re.findall(r"url\(\"?(/[^\")]+)", open(os.path.join(dp, f), encoding="utf-8").read()):
                if not os.path.exists(os.path.join(root, u.lstrip("/"))):
                    bad.setdefault(u, set()).add(f)
for u, s in sorted(bad.items()):
    print(u, "<-", ", ".join(sorted(s)[:3]))
print("broken:", len(bad))
sys.exit(1 if bad else 0)
