import json, os, zipfile

ROOT = r"C:\Users\owenlee\Downloads\Google SEO\xoenglish-chrome-extension"
DIST = os.path.join(ROOT, "dist")
os.makedirs(DIST, exist_ok=True)

FILES = [
    "background.js",
    "popup.html",
    "popup.css",
    "popup.js",
    "LICENSE",
    "icons/icon16.png",
    "icons/icon32.png",
    "icons/icon48.png",
    "icons/icon128.png",
] + [
    f"_locales/{loc}/messages.json"
    for loc in ("en", "zh_CN", "zh_TW", "ja", "ko", "es", "fr", "de", "pt_BR", "ru")
    if os.path.exists(os.path.join(ROOT, "_locales", loc, "messages.json"))
]

with open(os.path.join(ROOT, "manifest.json"), encoding="utf-8") as f:
    base_manifest = json.load(f)

ver = base_manifest.get("version", "1.2.0")

# 1. Chrome & Microsoft Edge MV3 zip
chrome_zip = os.path.join(DIST, f"xoenglish-chrome-edge-v{ver}.zip")
with zipfile.ZipFile(chrome_zip, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.writestr("manifest.json", json.dumps(base_manifest, ensure_ascii=False, indent=2) + "\n")
    for rel in FILES:
        zf.write(os.path.join(ROOT, rel), rel)
print("BUILT:", chrome_zip, os.path.getsize(chrome_zip))

# 2. Mozilla Firefox MV3 zip
ff_manifest = json.loads(json.dumps(base_manifest))
ff_manifest["background"] = {"scripts": ["background.js"]}
ff_manifest["browser_specific_settings"] = {
    "gecko": {
        "id": "extension@xoenglish.com",
        "strict_min_version": "109.0",
        "data_collection_permissions": {
            "required": ["none"]
        }
    }
}
ff_zip = os.path.join(DIST, f"xoenglish-firefox-v{ver}.zip")
with zipfile.ZipFile(ff_zip, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.writestr("manifest.json", json.dumps(ff_manifest, ensure_ascii=False, indent=2) + "\n")
    for rel in FILES:
        zf.write(os.path.join(ROOT, rel), rel)
print("BUILT:", ff_zip, os.path.getsize(ff_zip))
