#!/usr/bin/env python3
"""Fetches the public pages used by the test set and writes them as readers see them on the site
(GitHub Docs: free/pro/team version, templates filled in). Run once; the result is committed.
Sources: github/docs (CC BY 4.0) and kubernetes/website (CC BY 4.0)."""
import json
import pathlib
import re
import subprocess
import urllib.request

import yaml

OUT = pathlib.Path(__file__).parent.parent / "data/sources"
GH = "https://raw.githubusercontent.com/github/docs/{}/"
K8S = "https://raw.githubusercontent.com/kubernetes/website/{}/content/en/docs/"
PAGES = {
    "github-rest-limits": ("gh", "content/rest/using-the-rest-api/rate-limits-for-the-rest-api.md", "https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api"),
    "github-search": ("gh", "content/rest/search/search.md", "https://docs.github.com/en/rest/search/search"),
    "github-graphql-limits": ("gh", "content/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api.md", "https://docs.github.com/en/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api"),
    "github-actions-limits": ("gh", "content/actions/reference/limits.md", "https://docs.github.com/en/actions/reference/limits"),
    "k8s-cronjob": ("k8s", "concepts/workloads/controllers/cron-jobs.md", "https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/"),
    "k8s-ttl": ("k8s", "concepts/workloads/controllers/ttlafterfinished.md", "https://kubernetes.io/docs/concepts/workloads/controllers/ttlafterfinished/"),
}
cache = {}


def head(repo):
    return subprocess.run(["git", "ls-remote", f"https://github.com/{repo}", "HEAD"], capture_output=True, text=True, check=True).stdout.split()[0]


def get(url):
    if url not in cache:
        with urllib.request.urlopen(url, timeout=30) as r:
            cache[url] = r.read().decode()
    return cache[url]


def conditions(t):
    """{% ifversion fpt or ghec %}..{% elsif %}..{% else %}..{% endif %} for the fpt version."""
    inner = re.compile(r"\{%-?\s*(ifversion|if)\s+([^%]*?)-?%\}((?:(?!\{%-?\s*(?:ifversion|if)\s).)*?)\{%-?\s*endif\s*-?%\}", re.S)

    def pick(m):
        parts = re.split(r"\{%-?\s*(elsif\s+[^%]*?|else)\s*-?%\}", m[3])
        branches = [(m[2], parts[0])] + [(c[5:].strip() if c.startswith("elsif") else "fpt", b) for c, b in zip(parts[1::2], parts[2::2])]
        return next((b for c, b in branches if re.search(r"(?<!not )\bfpt\b", c)), "")
    while inner.search(t):
        t = inner.sub(pick, t)
    return t


def github(path, base):
    t = get(base + path)

    def fill(m):
        kind, key = m[1], m[2]
        if kind == "reusables":
            return github("data/reusables/" + key.replace(".", "/") + ".md", base)
        file, *rest = key.split(".")
        v = yaml.safe_load(get(base + f"data/variables/{file}.yml"))
        for k in rest:
            v = v[k]
        return re.sub(r"\{%-?\s*data\s+(\w+)\.([\w.-]+)\s*-?%\}", fill, conditions(str(v))).strip()
    t = conditions(t)
    t = re.sub(r"\{%-?\s*data\s+(\w+)\.([\w.-]+)\s*-?%\}", fill, t)
    return re.sub(r"\{%-?\s*octicon[^%]*?aria-label=\"([^\"]+)\"[^%]*%\}", r"\1", conditions(t))


def k8s(path, base):
    t = get(base + path)
    t = re.sub(r"\{\{<\s*glossary_tooltip[^>]*?text=\"([^\"]+)\"[^>]*>\}\}", r"\1", t)
    t = re.sub(r"\{\{<\s*glossary_tooltip[^>]*?term_id=\"([^\"]+)\"[^>]*>\}\}", r"\1", t)
    t = re.sub(r"\{\{<\s*feature-state[^>]*?for_k8s_version=\"([^\"]+)\"[^>]*?state=\"([^\"]+)\"[^>]*>\}\}", r"FEATURE STATE: Kubernetes \1 [\2]", t)
    t = re.sub(r"\{\{[<%]\s*/?\s*(note|caution|warning)\s*[>%]\}\}", "", t)
    return re.sub(r"<!--.*?-->", "", re.sub(r"\{\{[<%].*?[>%]\}\}", "", t), flags=re.S)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    commits = {"gh": head("github/docs"), "k8s": head("kubernetes/website")}
    index = {}
    for name, (kind, path, url) in PAGES.items():
        t = (github if kind == "gh" else k8s)(path, (GH if kind == "gh" else K8S).format(commits[kind]))
        title = re.search(r"^title:\s*(.+)$", t, re.M)[1].strip("'\"")
        t = re.sub(r"\A---.*?\n---\n", "", t, flags=re.S)
        assert "{%" not in t and "{{" not in t, (name, re.findall(r"\{[%{].{0,60}", t)[:5])
        (OUT / f"{name}.md").write_text(f"# {title}\n\n" + re.sub(r"\n{3,}", "\n\n", t).strip() + "\n", encoding="utf-8")
        index[name] = {"title": title, "url": url, "repo": "github/docs" if kind == "gh" else "kubernetes/website", "commit": commits[kind], "licence": "CC BY 4.0"}
        print(name, len(t.split()))
    (OUT / "index.json").write_text(json.dumps(index, indent=1) + "\n")


if __name__ == "__main__":
    main()
