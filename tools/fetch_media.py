"""Download every image and audio file used by the deck from Wikimedia Commons.

    python tools/fetch_media.py --out media

Reads MEDIA_CREDITS.csv (file name used in the deck + Commons title). Images are downloaded as 500 px
previews and audio as the original file. It is slow on purpose (a few seconds per file) to respect
Wikimedia's rate limits, and it can be re-run: files that already exist are skipped.
Check each file's licence on its Commons page (linked in MEDIA_CREDITS.csv) before reusing it elsewhere.
"""
import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "MusicHistoryAnkiDeck/1.0 (open-source educational Anki deck; https://github.com/SamDozer/music-history-anki-deck)"}
AUDIO_EXT = {"ogg", "oga", "opus", "wav", "mp3", "flac", "webm", "mid", "midi"}


def get(url, binary=False):
    for attempt in range(8):
        try:
            time.sleep(4 if binary else 1.5)
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=90) as r:
                data = r.read()
            return data if binary else json.loads(data.decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(25 * (attempt + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            time.sleep(10 * (attempt + 1))
    raise RuntimeError("gave up: " + url)


def resolve(title):
    params = {"action": "query", "format": "json", "titles": "File:" + title, "prop": "imageinfo",
              "iiprop": "url|mime", "iiurlwidth": 500}
    page = list(get(API + "?" + urllib.parse.urlencode(params))["query"]["pages"].values())[0]
    if "imageinfo" not in page:
        return None
    return page["imageinfo"][0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--credits", default=os.path.join(os.path.dirname(__file__), "..", "MEDIA_CREDITS.csv"))
    ap.add_argument("--out", default="media")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rows = list(csv.DictReader(open(a.credits, encoding="utf-8")))
    ok = failed = 0
    for r in rows:
        dest = os.path.join(a.out, r["file_in_deck"])
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            ok += 1
            continue
        try:
            info = resolve(r["commons_title"])
            if not info:
                print("not found on Commons:", r["commons_title"])
                failed += 1
                continue
            ext = r["file_in_deck"].rsplit(".", 1)[-1].lower()
            url = info["url"] if ext in AUDIO_EXT else (info.get("thumburl") or info["url"])
            open(dest, "wb").write(get(url, binary=True))
            ok += 1
            print("ok", r["file_in_deck"], flush=True)
        except Exception as e:
            print("failed (re-run to retry):", r["file_in_deck"], str(e)[:80], flush=True)
            failed += 1
    print("done: %d present, %d failed of %d" % (ok, failed, len(rows)))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
