import json
import os
import re

cap_path = "capacitor.config.json"
app_name = "Toko Mini Grosir"
app_id = "com.donyfar90.tokominigrosir"

if os.path.exists(cap_path):
    with open(cap_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)
        app_name = cfg.get("appName") or app_name
        app_id = cfg.get("appId") or app_id

slug = re.sub(r"[^a-z0-9]+", "-", app_name.lower()).strip("-") or "toko-mini-grosir"
safe_xml_name = app_name.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

strings_xml = "android/app/src/main/res/values/strings.xml"
if os.path.exists(strings_xml):
    with open(strings_xml, "r", encoding="utf-8") as f:
        xml = f.read()
    xml = re.sub(r'(<string name="app_name">).*?(</string>)', rf"\g<1>{safe_xml_name}\g<2>", xml)
    xml = re.sub(r'(<string name="title_activity_main">).*?(</string>)', rf"\g<1>{safe_xml_name}\g<2>", xml)
    xml = re.sub(r'(<string name="package_name">).*?(</string>)', rf"\g<1>{app_id}\g<2>", xml)
    xml = re.sub(r'(<string name="custom_url_scheme">).*?(</string>)', rf"\g<1>{app_id}\g<2>", xml)
    with open(strings_xml, "w", encoding="utf-8") as f:
        f.write(xml)

gh_env = os.environ.get("GITHUB_ENV")
if gh_env:
    with open(gh_env, "a", encoding="utf-8") as f:
        f.write(f"APP_TITLE={app_name}\n")
        f.write(f"APK_SLUG={slug}\n")
        f.write(f"APK_FILENAME={slug}.apk\n")

print(f'Synced branding -> APP_TITLE="{app_name}", APK_FILENAME="{slug}.apk"')
