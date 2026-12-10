#!/usr/bin/env python3
"""promo_deliver.py — promo stage 10 prep: the thumbnail and youtube.json next to the final mp4.

Nothing is uploaded here (publishing waits for Matt's OK, then stages/10_deliver/published.md).
  * FINAL AUDIO GATE first (final_audio_gate.py, 2026-11-02): final/<film>.mp4 is re-mastered in place to
    promo.json gates.deliver_lufs (default -14 LUFS integrated) with a static two-pass gain, true peak
    <= gates.true_peak_max (-1 dBTP), and REJECTED when its decoded audio is shorter than the picture.
    Report: final/audio_gate.json. A FAIL stops here (exit 1): no thumbnail, no youtube.json.
  * final/thumbnail.png, 1280x720: the CLEAN source frame of the shot under the title slam + 0.8 s
    (else the middle of line 1), graded down on the left, the brand in big type and promo.json youtube.thumb_text
    (default: the end card tagline) under it.
  * final/poster.jpg (+ final/vertical/poster.jpg when the 9:16 composition exists): poster_frame.py, the
    best real frame of the final beat, or the QC jury's pick when a report names one (2026-11-02).
  * final/youtube.json: title, description, tags, category, language, made_for_kids false, files
    (the Sitka youtube.json shape). Title/description/tags come from promo.json "youtube"; the
    description gets the script's lines appended when promo.json leaves it empty.
Usage:  ~/chatterbox-env/bin/python pipeline-tools/promo_deliver.py projects/<film>
Exit 0 = audio gate passed, both written; 1 = the final audio gate FAILED (message says why); 2 = no final mp4.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from final_audio_gate import gate as audio_gate  # noqa: E402
from poster_frame import make_poster  # noqa: E402
from promo_common import load_promo, parse_script, run  # noqa: E402

FONT = "/System/Library/Fonts/Avenir Next.ttc"


def main() -> int:
    film = Path(sys.argv[1]).resolve()
    cfg = load_promo(film)
    mp4 = film / "final" / f"{film.name}.mp4"
    if not mp4.exists():
        print(f"[deliver] no {mp4.relative_to(film)}", file=sys.stderr)
        return 2
    g = cfg["gates"]
    ag = audio_gate(mp4, mp4, lufs=float(g.get("deliver_lufs", -14.0)), tp_max=float(g.get("true_peak_max", -1.0)))
    (film / "final" / "audio_gate.json").write_text(json.dumps(ag, indent=1))
    print(f"[deliver] FINAL AUDIO GATE {ag['verdict']}: {ag['why']}")
    if ag["verdict"] == "FAIL":
        print("[deliver] stopped: the final master is not deliverable (final/audio_gate.json)", file=sys.stderr)
        return 1
    vmp4 = film / "final" / "vertical" / f"{film.name}_vertical.mp4"
    if vmp4.exists():   # the 9:16 composition is a deliverable too: same master rules
        vg = audio_gate(vmp4, vmp4, lufs=float(g.get("deliver_lufs", -14.0)), tp_max=float(g.get("true_peak_max", -1.0)))
        (film / "final" / "vertical" / "audio_gate.json").write_text(json.dumps(vg, indent=1))
        print(f"[deliver] FINAL AUDIO GATE (vertical) {vg['verdict']}: {vg['why']}")
        if vg["verdict"] == "FAIL":
            print("[deliver] stopped: the vertical master is not deliverable (final/vertical/audio_gate.json)",
                  file=sys.stderr)
            return 1
    edl = json.loads((film / "edl.json").read_text())
    words = json.loads((film / "vo" / "words.json").read_text())
    t = (edl["titles"][0]["rec_in"] + 0.8) if edl.get("titles") else \
        (words["lines"][0]["start"] + words["lines"][0]["end"]) / 2
    if cfg["youtube"].get("thumb_t") is not None:   # 12/09: pick the source frame (final-timeline seconds)
        t = float(cfg["youtube"]["thumb_t"])
    raw = film / "final" / "_thumb_src.png"
    # the CLEAN source frame of the shot under t (the cut itself has the title, bug and callouts burned in,
    # and the first thumbnail stacked a second SITKA over the slam's own)
    sh = next((x for x in edl["shots"] if x["rec_in"] <= t < x["rec_out"]), edl["shots"][0])
    src_t = float(sh["src_in"]) + (t - float(sh["rec_in"]))
    if sh.get("kind") == "image":
        run(["ffmpeg", "-v", "error", "-y", "-i", film / sh["file"], "-frames:v", "1",
             "-vf", "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720", raw])
    else:
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{src_t:.3f}", "-i", film / sh["file"], "-frames:v", "1",
             "-vf", "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720", raw])
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    im = Image.open(raw).convert("RGBA")
    W, H = im.size
    grad = Image.new("L", (W, 1))
    for x in range(W):
        grad.putpixel((x, 0), int(200 * max(0.0, 1 - x / (W * 0.62))))
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    shade.putalpha(grad.resize((W, H)))
    im = Image.alpha_composite(im, shade)
    d = ImageDraw.Draw(im)
    brand = cfg.get("brand") or cfg["endcard"].get("title") or film.name
    sub = cfg["youtube"].get("thumb_text") or cfg["endcard"].get("tagline") or ""
    # 11/03: a fixed 170 px clipped long brands ("STORY FORGE" ran off the right edge); shrink to fit W - 120
    size = 170
    fb = ImageFont.truetype(FONT, size, index=8)
    while size > 60 and ImageDraw.Draw(im).textlength(brand, font=fb) > W - 120:
        size -= 6
        fb = ImageFont.truetype(FONT, size, index=8)
    fs = ImageFont.truetype(FONT, 56, index=2)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((64, 196), brand, font=fb, fill=(0, 0, 0, 200))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(im)
    d.text((60, 190), brand, font=fb, fill=(255, 255, 255, 255))
    l, tp, r, b = d.textbbox((60, 190), brand, font=fb)
    d.rectangle([62, b + 18, 62 + (r - l) * 0.55, b + 28], fill=(251, 191, 36, 255))
    if sub:
        d.text((62, b + 48), sub, font=fs, fill=(255, 255, 255, 240))
    thumb = film / "final" / "thumbnail.png"
    im.convert("RGB").save(thumb)
    raw.unlink()
    # a poster.jpg per deliverable (2026-11-02): the best real frame of the final beat, each from its own composition
    posters = {}
    for key, vid, edl_p, outp in (("poster", mp4, film / "edl.json", film / "final" / "poster.jpg"),
                                   ("vertical_poster", vmp4, film / "final" / "vertical" / "edl.json",
                                    film / "final" / "vertical" / "poster.jpg")):
        if not vid.exists():
            continue
        try:
            pm = make_poster(vid, outp, film, json.loads(edl_p.read_text()) if edl_p.exists() else None)
            posters[key] = str(outp.relative_to(film / "final"))
            print(f"[deliver] {outp.relative_to(film)} ({pm['t']:.2f}s, {pm['source']})")
        except Exception as e:
            print(f"[deliver] POSTER NOT WRITTEN for {vid.name}: {e}", file=sys.stderr)
    yt = cfg["youtube"]
    desc = yt.get("description") or "\n\n".join(ln["text"] for ln in parse_script(film / "script.md"))
    chapters, why = [], ""
    if yt.get("chapters"):
        words = json.loads((film / "vo" / "words.json").read_text())["words"]
        total = float(json.loads((film / "edl.json").read_text())["dur"])
        for k, ch in enumerate(yt["chapters"]):
            ws = [w for w in words if w["line"] == int(ch["line"])]
            at = 0 if k == 0 else int(ws[0]["start"]) if ws else None
            if at is None:
                why = f"chapter '{ch['title']}' names line {ch['line']}, which has no words"
                break
            chapters.append({"t": at, "stamp": f"{at // 60}:{at % 60:02d}", "title": ch["title"], "line": ch["line"]})
        ends = [c["t"] for c in chapters[1:]] + [int(total)]
        short = [c["title"] for c, e in zip(chapters, ends) if e - c["t"] < 10]
        if not why and (len(chapters) < 3 or short):
            why = "YouTube needs >= 3 chapters of >= 10 s each" + (f" (short: {', '.join(short)})" if short else "")
        if why:
            print(f"[deliver] CHAPTERS NOT WRITTEN: {why}", file=sys.stderr)
            chapters = []
        else:
            desc = desc.rstrip() + "\n\nChapters\n" + "\n".join(f"{c['stamp']} {c['title']}" for c in chapters)
    meta = {"title": yt.get("title") or cfg.get("title") or brand, "description": desc, "tags": yt.get("tags", []),
            "category": yt.get("category", "Science & Technology"), "language": "en", "made_for_kids": False,
            "files": {"video": mp4.name, "thumbnail": thumb.name, **posters,
                      **({"vertical": str(vmp4.relative_to(film / "final"))} if vmp4.exists() else {})},
            **({"chapters": [{"start": c["stamp"], "title": c["title"]} for c in chapters]} if chapters else {})}
    (film / "final" / "youtube.json").write_text(json.dumps(meta, indent=1))
    print(f"[deliver] final/thumbnail.png (frame at {t:.2f}s) + final/youtube.json ('{meta['title'][:60]}')")
    return 0


if __name__ == "__main__":
    sys.exit(main())
