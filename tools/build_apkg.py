"""Build the Anki packages (.apkg) from data/cards.json and a folder of media files.

    pip install genanki
    python tools/build_apkg.py --media path/to/media --out dist

Produces two packages:
    Music-History-full.apkg   all cards, images and audio
    Music-History-lite.apkg   all cards, images only (smaller; audio items removed)

The media folder is created with tools/fetch_media.py, which downloads every file listed in
MEDIA_CREDITS.csv from Wikimedia Commons.
"""
import argparse
import json
import os
import re
import sys
import zlib

import genanki

MODEL_ID = 1607392319
AUDIO_EXT = {"ogg", "oga", "opus", "wav", "mp3", "flac", "webm", "mid", "midi"}
ITEM_RE = re.compile(r'<div class="mediaitem">(?:\[sound:([^\]]+)\]|<img src="([^"]+)">)<div class="cap">.*?</div></div>', re.S)

CSS = (".card{font-family:Arial;font-size:20px;text-align:left;color:#222;background:#fff}"
       ".ctx{margin-top:14px;font-size:16px;color:#444}.listen{margin-top:10px;font-size:15px;color:#245}"
       ".src{margin-top:10px;font-size:12px;color:#888}"
       ".media{margin-top:14px;text-align:center}.media img{max-width:100%;max-height:300px}"
       ".media .cap{font-size:12px;color:#888;margin-top:4px}")

AFMT = ("{{FrontSide}}<hr id=answer>{{Back}}"
        "{{#Media}}<div class=media>{{Media}}</div>{{/Media}}"
        "{{#Context and Interpretation}}<div class=ctx>{{Context and Interpretation}}</div>{{/Context and Interpretation}}"
        "{{#Listening}}<div class=listen><b>Listen:</b> {{Listening}}</div>{{/Listening}}"
        "{{#Source}}<div class=src>{{Source}}</div>{{/Source}}")

MODEL = genanki.Model(
    MODEL_ID, "Music Card",
    fields=[{"name": n} for n in ["Front", "Back", "Media", "Context and Interpretation", "Listening", "Source"]],
    templates=[{"name": "Card 1", "qfmt": "{{Front}}", "afmt": AFMT}],
    css=CSS,
)

DESCRIPTION = ("A free, source-cited study deck on music history: foundations, Western art music, jazz and blues, rock, metal, soul and "
               "funk, hip-hop, Brazilian music, electronic music, music and society, artists and albums. Licence CC BY-SA 4.0; "
               "images and audio come from Wikimedia Commons and are credited on each card. Source: "
               "https://github.com/SamDozer/music-history-anki-deck")


def deck_id(name):
    return 1700000000 + (zlib.crc32(name.encode("utf-8")) % 200000000)


def build(cards, media_dir, out_path, with_audio):
    decks = {}

    def get_deck(name):
        if name not in decks:
            decks[name] = genanki.Deck(deck_id(name), name, description=DESCRIPTION if name == "Music History" else "")
        return decks[name]

    get_deck("Music History")
    used = []
    missing = []
    for c in cards:
        media = c["Media"]
        if not with_audio:
            def repl(m):
                fn = m.group(1) or m.group(2)
                return m.group(0) if fn.rsplit(".", 1)[-1].lower() not in AUDIO_EXT else ""
            media = ITEM_RE.sub(repl, media)
        for m in ITEM_RE.finditer(media):
            fn = m.group(1) or m.group(2)
            p = os.path.join(media_dir, fn)
            if os.path.exists(p):
                used.append(p)
            else:
                missing.append(fn)
        note = genanki.Note(
            model=MODEL, guid=genanki.guid_for("music-history", str(c["id"])),
            fields=[c["Front"], c["Back"], media, c["Context and Interpretation"], c["Listening"], c["Source"]],
            tags=[t.replace(" ", "_") for t in c["tags"]],
        )
        get_deck(c["deck"]).add_note(note)
    pkg = genanki.Package(list(decks.values()))
    pkg.media_files = sorted(set(used))
    pkg.write_to_file(out_path)
    return len(cards), len(set(used)), missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cards", default=os.path.join(os.path.dirname(__file__), "..", "data", "cards.json"))
    ap.add_argument("--media", required=True)
    ap.add_argument("--out", default="dist")
    a = ap.parse_args()
    cards = json.load(open(a.cards, encoding="utf-8"))
    os.makedirs(a.out, exist_ok=True)
    for name, audio in (("Music-History-full.apkg", True), ("Music-History-lite.apkg", False)):
        path = os.path.join(a.out, name)
        n, files, missing = build(cards, a.media, path, audio)
        print("%s: %d cards, %d media files, %.1f MB, missing files: %d" % (name, n, files, os.path.getsize(path) / 1e6, len(missing)))
        for m in missing[:10]:
            print("   missing:", m)
    return 0


if __name__ == "__main__":
    sys.exit(main())
