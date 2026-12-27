#!/usr/bin/env python3
"""The part of the check that no model decides. Standard library only.

  check.py save <url-or-file> <out-dir>          keeps the full text of a source and says if it is complete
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


def judge_claim(c, sources):
    """The model's verdict, after the rules. Returns (verdict, reasons for lowering it)."""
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
        missing = numbers(c.get("claim", "")) - numbers(c["quote"])
        if v == "confirmed" and missing:
            return "partly", ["numbers not in the quote: " + ", ".join(sorted(missing))]
    return v, []


def load_sources(out_dir):
    found = {}
    for m in pathlib.Path(out_dir).glob("*.json"):
        meta = json.loads(m.read_text(encoding="utf-8"))
        if "sha256" in meta and "source" in meta:
            pair = (meta, m.with_suffix(".txt").read_text(encoding="utf-8"))
            found[meta["id"]] = found[meta["source"]] = pair
    return found


def judge(claims, sources, level):
    rows = []
    for i, c in enumerate(claims, 1):
        v, why = judge_claim(c, sources)
        meta = (sources.get(c.get("source")) or ({},))[0]
        rows.append({"id": c.get("id", i), "claim": c.get("claim", ""), "verdict": v, "model_verdict": c.get("verdict"), "lowered_because": why,
                     "quote": c.get("quote"), "missing": c.get("missing"), "source": meta.get("source", c.get("source")),
                     "source_date": meta.get("source_date"), "read_at": meta.get("read_at"), "stops": v in STOPS[level]})
    stop = not rows or any(r["stops"] for r in rows)
    return {"level": level, "decision": "stop" if stop else "pass", "claims": rows}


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
    o = p.parse_args(argv)
    if o.cmd == "save":
        meta = save(o.where, o.out_dir)
        print(json.dumps(meta, indent=1, ensure_ascii=False))
        return 0
    try:
        claims = json.loads(pathlib.Path(o.verdicts).read_text(encoding="utf-8"))["claims"]
        if not isinstance(claims, list) or not all(isinstance(c, dict) for c in claims):
            raise TypeError("claims must be a list of objects")
        report = judge(claims, load_sources(o.out_dir), o.level)
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"cannot read the verdicts: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=1, ensure_ascii=False))
    return int(report["decision"] == "stop")


if __name__ == "__main__":
    sys.exit(main())
