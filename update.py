import hashlib, json, os, re, urllib.request

# (репозиторий GitHub, имя в менеджере, имя файла на PS5 без расширения, категория)
SOURCES = [
    ("Fenix46/kstuff-ng-14.xx", "kstuff-ng 14.xx (Fenix46)", "kstuff-ng-14xx", "Kernel"),
    ("Pharaoh2k/kstuff-ng-p2k", "kstuff-ng-p2k (Pharaoh2k)", "kstuff-ng-p2k", "Kernel"),
    ("amrly02/elnino-autoloader", "ElNino Autoloader (amrly02)", "elnino-autoloader-amrly02", "Loaders"),
    ("eymenhuda/elnino-autoloader", "ElNino Autoloader (eymenhuda)", "elnino-autoloader-eymenhuda", "Loaders"),
    ("Edigax/ps5-14xx-host", "PS5 14.xx Host (Edigax)", "ps5-14xx-host-edigax", "Loaders"),
]
EXTS = (".elf", ".bin", ".lua")
OUT = "payloads.json"

def get(url):
    headers = {"User-Agent": "payload-repo"}
    token = os.environ.get("GITHUB_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return r.read()

def fetch(repo, name, prefix, category):
    rel = json.loads(get(f"https://api.github.com/repos/{repo}/releases/latest"))
    assets = [a for a in rel["assets"] if a["name"].lower().endswith(EXTS)]
    if not assets:
        raise ValueError(f"нет .elf/.bin/.lua, файлы: {[a['name'] for a in rel['assets']]}")
    items = []
    for a in assets:
        stem, ext = os.path.splitext(a["name"])
        title, filename = name, prefix + ext.lower()
        if len(assets) > 1:
            # убираем версию, чтобы имя файла не менялось от релиза к релизу
            stem = re.sub(r"[-_]?v?\d+(\.\d+)+", "", stem)
            title, filename = f"{name}: {stem}", f"{prefix}-{stem}{ext.lower()}"
        items.append({
            "name": title,
            "filename": filename,
            "url": a["browser_download_url"],
            "version": rel["tag_name"],
            "description": f"https://github.com/{repo}",
            "category": category,
            "checksum": hashlib.sha256(get(a["browser_download_url"])).hexdigest(),
        })
    return items

def main():
    old = []
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8") as f:
            old = json.load(f)["payloads"]
    payloads, ok = [], 0
    for source in SOURCES:
        repo = source[0]
        try:
            payloads += fetch(*source)
            ok += 1
        except Exception as e:
            # один сломанный источник не мешает остальным: оставляем прошлую запись
            print(f"::warning::{repo}: {e}")
            payloads += [p for p in old if p["description"] == f"https://github.com/{repo}"]
    if not ok:
        raise SystemExit("Не удалось обновить ни один источник")
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"name": "My PS5 14.xx payloads", "payloads": payloads}, f, indent=2, ensure_ascii=False)
        f.write("\n")

if __name__ == "__main__":
    main()
