#!/usr/bin/env python3
"""The report of check.py as a table for the GitHub job page. The claims come from an agent, so everything is escaped."""
import html
import json
import pathlib
import sys


def cell(s):
    return html.escape(" ".join(str(s or "").split()))


def summary(report):
    rows = "".join("<tr>" + "".join(f"<td>{cell(x)}</td>" for x in (
        "stops" if r["stops"] else "", r["claim"], r["verdict"].replace("_", " "), r["quote"], r["source"], "; ".join(r["lowered_because"]) or r["missing"])) + "</tr>" for r in report["claims"])
    head = "".join(f"<th>{h}</th>" for h in ("", "Claim", "Verdict", "Quote", "Source", "Note"))
    return (f"## Agent handoff check: {report['decision']} (level: {report['level']})\n\n"
            f"The script checked that each quote is in its source. Whether the quote supports the claim is for a person to compare below.\n\n"
            f"<table><tr>{head}</tr>{rows}</table>\n")


if __name__ == "__main__":
    print(summary(json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))))
