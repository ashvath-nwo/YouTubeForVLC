import urllib.request
import json
import sys

OWNER = "ashvath-nwo"
REPO = "YouTubeForVLC"

CURRENT_VERSION = "2.1"

API = f"https://api.github.com/repos/{OWNER}/{REPO}/releases/latest"

print()
print("============================================")
print("          YouTube For VLC")
print("============================================")

try:
    req = urllib.request.Request(
        API,
        headers={"User-Agent": "YouTube-For-VLC"}
    )

    with urllib.request.urlopen(req, timeout=10) as response:
        release = json.loads(response.read().decode("utf-8"))

    latest = release["tag_name"].lstrip("v")
    name = release.get("name") or release["tag_name"]
    changelog = release.get("body") or "No changelog provided."

    print()
    print("Current Version :", CURRENT_VERSION)
    print("Latest Version  :", latest)

    if latest != CURRENT_VERSION:
        print()
        print(" [UPDATE] New version available! Update now in Options!")
        print()
        print("What's new in", name)
        print("--------------------------------------------")
        print(changelog)
        print("--------------------------------------------")
        print()
        print("Download:")
        print(release["html_url"])
    else:
        print()
        print("You are using the latest version!")

except Exception as e:
    print()
    print("[INFO] Unable to check for updates.")
    print("Reason:", e)

print()
print("============================================")
print()
