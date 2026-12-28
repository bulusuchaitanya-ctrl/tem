"""Copy the temple's latest Instagram posts into the website.

Runs on a schedule (see .github/workflows/instagram.yml). It uses Instagram's
official API (Instagram API with Instagram Login), downloads the newest photos
into ig/, and writes ig/feed.json, which index.html reads. No widget or
third-party service is involved.

Needs the environment variable IG_TOKEN: a long-lived Instagram User access
token for the temple's Instagram professional (Business or Creator) account.
With --refresh, it also refreshes the token and prints the new one to stdout.
"""
import json, os, sys, urllib.parse, urllib.request
from datetime import datetime, timezone
from pathlib import Path

API = "https://graph.instagram.com"
VERSION = "v26.0"  # current Graph API version when this was written; update if Meta retires it
KEEP = 8
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "ig"


def get(url, params):
    q = urllib.parse.urlencode(params)
    with urllib.request.urlopen(f"{url}?{q}", timeout=30) as r:
        return json.load(r)


def refresh(token):
    data = get(f"{API}/refresh_access_token", {"grant_type": "ig_refresh_token", "access_token": token})
    return data["access_token"]


def main():
    token = os.environ.get("IG_TOKEN", "").strip()
    if not token:
        sys.exit("IG_TOKEN is not set")
    if "--refresh" in sys.argv:
        print(refresh(token))
        return

    fields = "id,caption,media_type,media_url,thumbnail_url,permalink,timestamp"
    data = get(f"{API}/{VERSION}/me/media", {"fields": fields, "limit": 20, "access_token": token})
    OUT.mkdir(exist_ok=True)
    posts, keep_files = [], set()
    for m in data.get("data", []):
        src = m.get("thumbnail_url") if m.get("media_type") == "VIDEO" else m.get("media_url")
        if not src or not m.get("permalink"):
            continue
        name = f"{m['id']}.jpg"
        path = OUT / name
        if not path.exists():
            with urllib.request.urlopen(src, timeout=60) as r:
                path.write_bytes(r.read())
        keep_files.add(name)
        posts.append({
            "id": m["id"],
            "image": f"ig/{name}",
            "permalink": m["permalink"],
            "caption": (m.get("caption") or "")[:300],
            "type": m.get("media_type"),
            "timestamp": m.get("timestamp"),
        })
        if len(posts) >= KEEP:
            break

    for f in OUT.glob("*.jpg"):
        if f.name not in keep_files:
            f.unlink()

    feed = {"updated": datetime.now(timezone.utc).isoformat(timespec="seconds"), "posts": posts}
    (OUT / "feed.json").write_text(json.dumps(feed, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Saved {len(posts)} posts")


if __name__ == "__main__":
    main()
