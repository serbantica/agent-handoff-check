#!/usr/bin/env python3
"""The part of the check that no model decides. Standard library only.

  check.py save <url-file-or-folder> <out-dir>   keeps the full text of a source, or of every text file in a folder
  check.py find <out-dir> <claim-id> <words>     searches everything saved, and logs that this claim was searched
  check.py judge <verdicts.json> <out-dir> [--level relaxed|balanced|strict]

`judge` can only lower a verdict, never raise one. It exits with 0 when the data may go on,
1 when it has to stop, 2 when the input cannot be read.
"""
import argparse
import datetime as dt
import hashlib
import html
import html.parser
import http.client
import json
import math
import pathlib
import re
import sys
import unicodedata
import urllib.error
import urllib.request

VERDICTS = ("confirmed", "partly", "not_found", "contradicted", "not_verifiable")
STOPS = {  # which verdicts stop the flow, by level
    "relaxed": {"contradicted"},
    "balanced": {"contradicted", "not_found"},
    "strict": {"contradicted", "not_found", "partly", "not_verifiable"},
}
MIN_QUOTE_WORDS = 4
MIN_SEARCHES = 2  # per claim, with different words, when more than one source was saved
SKIP_DIRS = {".git", "node_modules", ".venv", "__pycache__", "dist", "build"}
STOPWORDS = set("a an and are as at be by can for from has have if in is it its of on or that the this to up was when which will with you your".split())
MIN_SOURCE_WORDS = 40
LOGIN = re.compile(r"\b(sign in|log in|login|enable javascript|verify you are human|access denied)\b", re.I)


class Text(html.parser.HTMLParser):
    """Visible text of a page, one line per block."""
    SKIP = {"script", "style", "noscript", "template", "svg"}
    BLOCK = {"p", "li", "tr", "br", "div", "section", "article", "pre", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th"}

    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        self.skip += tag in self.SKIP
        if tag in self.BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip:
            self.skip -= 1
        if tag in self.BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def page_text(raw):
    p = Text()
    p.feed(raw)
    p.close()
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", "".join(p.out))).strip()


def completeness(text, raw="", is_html=False, status=200, declared=None, received=None):
    """Reasons to believe that this is not the whole source. An empty list means none was found."""
    out = []
    if status != 200:
        out.append(f"the server answered {status}")
    if declared is not None and received is not None and received < declared:
        out.append(f"received {received} of {declared} bytes")
    if is_html and "<html" in raw.lower() and "</html>" not in raw.lower():
        out.append("the page ends before its closing tag")
    words = len(text.split())
    if words < MIN_SOURCE_WORDS:
        out.append(f"only {words} words of text")
    if words < 200 and LOGIN.search(text):
        out.append("looks like a sign-in or blocking page")
    if re.search(r"(\[\s*(truncated|\.\.\.|…)\s*\]|(content|output|text) truncated)\W*$", text[-200:], re.I):
        out.append("the text says that it was cut")
    if words < 400 and re.search(r"\b(here is a summary|summary of (the|this)|the (page|article|document) (says|explains|covers|describes))\b", text[:400], re.I):
        out.append("reads like a summary, not the source")
    last = re.split(r"\n\s*\n", text)[-1].split()
    if not is_html and len(last) >= 8 and last[-1][-1].isalnum() and "|" not in last:
        out.append("the last sentence has no end")
    if text.count("```") % 2:
        out.append("a code block is never closed")
    return out


def save(where, out_dir):
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    raw, status, declared, received, kind, modified = "", 200, None, None, "", None
    if re.match(r"https?://", where):
        try:
            req = urllib.request.Request(where, headers={"User-Agent": "check-agent-data"})
            with urllib.request.urlopen(req, timeout=30) as r:
                body = r.read()
                status, kind, modified = r.status, r.headers.get_content_type(), r.headers.get("Last-Modified")
                declared = int(r.headers["Content-Length"]) if r.headers.get("Content-Length") else None
                received = len(body)
                raw = body.decode(r.headers.get_content_charset() or "utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            status = e.code
        except (OSError, ValueError, http.client.HTTPException) as e:
            status = f"no page ({type(e).__name__})"
    else:
        path = pathlib.Path(where)
        try:
            raw = path.read_text(encoding="utf-8", errors="replace")
            modified = dt.datetime.fromtimestamp(path.stat().st_mtime, dt.timezone.utc).isoformat()
        except OSError as e:
            status = f"no file ({type(e).__name__})"
    is_html = "html" in kind or bool(re.match(r"\s*(<!doctype html|<html)", raw, re.I))
    text = page_text(raw) if is_html else raw.strip()
    problems = completeness(text, raw, is_html, status, declared, received)
    sid = hashlib.sha256(where.encode()).hexdigest()[:10]
    (out / f"{sid}.txt").write_text(text, encoding="utf-8")
    meta = {"id": sid, "source": where, "read_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
            "source_date": modified, "words": len(text.split()), "complete": not problems, "problems": problems,
            "sha256": hashlib.sha256(text.encode()).hexdigest()}
    (out / f"{sid}.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
    return meta


def save_folder(where, out_dir):
    """Every readable text file. A local file is read whole, so only an unreadable one is incomplete."""
    out, root, metas = pathlib.Path(out_dir), pathlib.Path(where), []
    out.mkdir(parents=True, exist_ok=True)
    now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    for f in sorted(root.rglob("*")):
        if not f.is_file() or SKIP_DIRS & set(f.relative_to(root).parts) or f.stat().st_size > 2_000_000:
            continue
        data = f.read_bytes()
        if b"\0" in data[:4096]:
            continue
        name, raw = f.relative_to(root).as_posix(), data.decode("utf-8", errors="replace")
        text = page_text(raw) if f.suffix.lower() in (".html", ".htm") else raw.strip()
        sid = hashlib.sha256(name.encode()).hexdigest()[:10]
        meta = {"id": sid, "source": name, "read_at": now, "source_date": None, "words": len(text.split()), "complete": bool(text),
                "problems": [] if text else ["the file is empty"], "sha256": hashlib.sha256(text.encode()).hexdigest()}
        (out / f"{sid}.txt").write_text(text, encoding="utf-8")
        (out / f"{sid}.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")
        metas.append(meta)
    return {"saved": len(metas), "words": sum(m["words"] for m in metas)}


def terms(s):
    out = []
    for w in re.findall(r"[a-z0-9]+", plain(s)):
        if w not in STOPWORDS:
            out.append(re.sub(r"[ey]$", "", re.sub(r"(ies|(?<=[sxz])es|(?<!s)s|ing|ed)$", "", w)) if len(w) > 4 else w)
    return out


def passages(sources):
    """(source name, paragraph, its terms) for every paragraph of every saved source."""
    out = []
    for name, (meta, text) in sources.items():
        if name == meta["source"]:
            title = terms(text.split("\n", 1)[0])
            out += [(name, p.strip(), terms(p) + title) for p in re.split(r"\n\s*\n", text) if p.strip()]
    return out


def cut(text, q, width):
    """A long passage is cut around the sentence that holds most of the words, never only at its start."""
    if len(text) <= width:
        return text
    starts = [0] + [m.end() for m in re.finditer(r"[.!?:]\s+|\n", text)]
    best = max(zip(starts, starts[1:] + [len(text)]), key=lambda s: len(q & set(terms(text[s[0]:s[1]]))))
    a = max(0, min(best[0] - width // 3, len(text) - width))
    return ("[cut] " if a else "") + text[a:a + width] + (" [cut]" if a + width < len(text) else "")


def find(index, words, top=10, width=700):
    """BM25, the usual ranking of search engines, over paragraphs."""
    n, q = len(index), set(terms(words))
    avg = sum(len(t) for _, _, t in index) / max(n, 1)
    df = {w: sum(w in t for _, _, t in index) for w in q}
    hits = []
    for name, text, t in index:
        score = sum(math.log(1 + (n - df[w] + .5) / (df[w] + .5)) * t.count(w) * 2.2 / (t.count(w) + 1.2 * (.25 + .75 * len(t) / avg)) for w in q if w in t)
        if score:
            hits.append((score, name, text))
    hits.sort(key=lambda h: (-h[0], h[1]))
    return {"searched_sources": len({x[0] for x in index}), "matches": len(hits), "shown": min(top, len(hits)),
            "passages": [{"source": s, "text": cut(t, q, width)} for _, s, t in hits[:top]]}


def plain(s):
    """Same words, whatever the typography: quotes, dashes, spaces, Markdown marks and links."""
    s = unicodedata.normalize("NFKC", html.unescape(s))
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"[‘’‚′]", "'", s)
    s = re.sub(r"[“”„″]", '"', s)
    s = re.sub(r"[‐‑‒–—−]", "-", s)
    s = re.sub(r"[*_`]", "", s)
    s = re.sub(r"[|#>]", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def numbers(s):
    return {n.replace(",", "").rstrip(".") for n in re.findall(r"\d[\d,]*(?:\.\d+)*", s)}


def judge_claim(c, sources, searches=None):
    """The model's verdict, after the rules. Returns (verdict, reasons for lowering it).

    With more than one source, a claim cannot be confirmed until the whole set was searched for it."""
    v = c.get("verdict")
    if v not in VERDICTS:
        return "not_verifiable", [f"unknown verdict {v!r}"]
    src = sources.get(c.get("source"))
    if src is None:
        return "not_verifiable", ["its source was never saved"]
    meta, text = src
    if hashlib.sha256(text.encode()).hexdigest() != meta.get("sha256"):
        return "not_verifiable", ["the saved source was changed after it was read"]
    if not meta["complete"]:
        # A contradiction seen in the part that was read still stands.
        if v != "contradicted":
            return "not_verifiable", ["source not read in full: " + "; ".join(meta["problems"])]
    if v == "contradicted":
        return v, []  # a bad quote must not turn a stop into a pass
    if v in ("confirmed", "partly"):
        q = plain(c.get("quote") or "")
        if len(q.split()) < MIN_QUOTE_WORDS:
            return "not_verifiable", [f"no quote of at least {MIN_QUOTE_WORDS} words"]
        if q not in plain(text):
            return "not_verifiable", ["the quote is not in the source"]
        quoted = c["quote"]
        if c.get("quote2"):
            other = sources.get(c.get("source2") or c.get("source"))
            if other is None or not other[0]["complete"] or len(plain(c["quote2"]).split()) < MIN_QUOTE_WORDS or plain(c["quote2"]) not in plain(other[1]):
                return "not_verifiable", ["the second quote is not in its source"]
            quoted += " " + c["quote2"]
        missing = numbers(c.get("claim", "")) - numbers(quoted)
        if v == "confirmed" and missing:
            return "partly", ["numbers not in the quote: " + ", ".join(sorted(missing))]
        done = {" ".join(sorted(set(terms(w)))) for w in (searches or {}).get(str(c.get("id")), [])} - {""}
        if v == "confirmed" and len({m["source"] for m, _ in sources.values()}) > 1 and len(done) < MIN_SEARCHES:
            return "not_verifiable", [f"the other sources were searched {len(done)} times for this claim, not {MIN_SEARCHES}"]
    return v, []


def load_sources(out_dir):
    found = {}
    for m in pathlib.Path(out_dir).glob("*.json"):
        meta = json.loads(m.read_text(encoding="utf-8"))
        if "sha256" in meta and "source" in meta:
            pair = (meta, m.with_suffix(".txt").read_text(encoding="utf-8"))
            found[meta["id"]] = found[meta["source"]] = pair
    return found


def load_searches(out_dir):
    out, log = {}, pathlib.Path(out_dir) / "searches.jsonl"
    for line in log.read_text(encoding="utf-8").splitlines() if log.exists() else []:
        s = json.loads(line)
        out.setdefault(str(s["claim"]), []).append(s["words"])
    return out


def judge(claims, sources, level, searches=None):
    rows = []
    for i, c in enumerate(claims, 1):
        v, why = judge_claim({"id": i, **c}, sources, searches)
        meta = (sources.get(c.get("source")) or ({},))[0]
        rows.append({"id": c.get("id", i), "claim": c.get("claim", ""), "verdict": v, "model_verdict": c.get("verdict"), "lowered_because": why,
                     "quote": c.get("quote"), "missing": c.get("missing"), "source": meta.get("source", c.get("source")),
                     "source_date": meta.get("source_date"), "read_at": meta.get("read_at"), "stops": v in STOPS[level]})
    stop = not rows or any(r["stops"] for r in rows)
    read = {m["source"] for m, _ in sources.values()}
    return {"level": level, "decision": "stop" if stop else "pass",
            "covered": f"{len(read)} saved sources. Nothing outside them was checked.", "claims": rows}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("save")
    a.add_argument("where")
    a.add_argument("out_dir")
    b = sub.add_parser("judge")
    b.add_argument("verdicts")
    b.add_argument("out_dir")
    b.add_argument("--level", choices=STOPS, default="strict")
    f = sub.add_parser("find")
    f.add_argument("out_dir")
    f.add_argument("claim")
    f.add_argument("words")
    o = p.parse_args(argv)
    if o.cmd == "save":
        meta = (save_folder if pathlib.Path(o.where).is_dir() else save)(o.where, o.out_dir)
        print(json.dumps(meta, indent=1, ensure_ascii=False))
        return 0
    if o.cmd == "find":
        found = find(passages(load_sources(o.out_dir)), o.words)
        with (pathlib.Path(o.out_dir) / "searches.jsonl").open("a", encoding="utf-8") as log:
            log.write(json.dumps({"claim": o.claim, "words": o.words}, ensure_ascii=False) + "\n")
        print(json.dumps(found, indent=1, ensure_ascii=False))
        return 0
    try:
        claims = json.loads(pathlib.Path(o.verdicts).read_text(encoding="utf-8"))["claims"]
        if not isinstance(claims, list) or not all(isinstance(c, dict) for c in claims):
            raise TypeError("claims must be a list of objects")
        report = judge(claims, load_sources(o.out_dir), o.level, load_searches(o.out_dir))
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"cannot read the verdicts: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=1, ensure_ascii=False))
    return int(report["decision"] == "stop")


if __name__ == "__main__":
    sys.exit(main())
