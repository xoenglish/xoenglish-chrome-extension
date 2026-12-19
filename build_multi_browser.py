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
]

with open(os.path.join(ROOT, "manifest.json"), encoding="utf-8") as f:
    base_manifest = json.load(f)

# 1. Chrome & Microsoft Edge MV3 zip
chrome_zip = os.path.join(DIST, "xoenglish-chrome-edge-v1.1.0.zip")
with zipfile.ZipFile(chrome_zip, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.writestr("manifest.json", json.dumps(base_manifest, indent=2) + "\n")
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
ff_zip = os.path.join(DIST, "xoenglish-firefox-v1.1.0.zip")
with zipfile.ZipFile(ff_zip, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.writestr("manifest.json", json.dumps(ff_manifest, indent=2) + "\n")
    for rel in FILES:
        zf.write(os.path.join(ROOT, rel), rel)
print("BUILT:", ff_zip, os.path.getsize(ff_zip))
