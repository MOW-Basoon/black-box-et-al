# SPDX-License-Identifier: Apache-2.0
"""Run the three synthetic examples and check their published documentation offline."""

import csv
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
EDITIONS = {"en": "README.md", "ko": "README.ko.md", "ja": "README.ja.md",
            "es": "README.es.md", "pt-br": "README.pt-BR.md"}
SIBLINGS = ("wom-research", "wom", "words-and-conditions")
SECTIONS = ("CONTRIBUTING.md", "LICENSING.md", "RESEARCH.md",
            "docs/data.md", "docs/methods.md")
RANK = "examples/mean-and-rank/"
PAIRS = "examples/shared-sentence/"
SCRIPTS = ("examples/minimal/check.py", RANK + "check.py", PAIRS + "check.py")
GUIDES = {base + page for base in ("", RANK, PAIRS) for page in EDITIONS.values()}
INDEXES = [page.replace("README", "INDEX") for page in EDITIONS.values()]
MIRRORS = {page.replace(".md", ".en.md"): page for page in
           ("README.md", "INDEX.md", RANK + "README.md", PAIRS + "README.md")}
DOCUMENTS = GUIDES.union(SECTIONS, INDEXES, MIRRORS, {"AGENTS.md", "CLAUDE.md"})
FILES = DOCUMENTS.union(SCRIPTS, {
    "examples/minimal/input.json", PAIRS + "cases.tsv", "LICENSE", "CITATION.cff", "documents.tsv",
    "tools/check_public.py", ".github/workflows/public-checks.yml",
})
LINK = re.compile(r"\]\(([^)]*)\)")
ANCHOR = re.compile(r'<a name="([^"]+)"></a>')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def catalogue():
    for alias, canonical in MIRRORS.items():
        require((ROOT / alias).read_bytes() == (ROOT / canonical).read_bytes(),
                f"{alias}: English copy differs from {canonical}")
    # The TSV column order is stable even when the language menu changes.
    languages = ("ko", "en", "ja", "es", "pt-BR")
    shared = {"examples/minimal": SCRIPTS[0], "docs": "docs/methods.md"}
    with (ROOT / "documents.tsv").open(encoding="utf-8", newline="") as source:
        records = csv.reader(source, delimiter="\t", strict=True)
        fields = ["document_id", *languages, "claims_or_input", "local_check", "group"]
        require(next(records, None) == fields, "documents.tsv: columns")
        seen = set()
        for values in records:
            row = dict(zip(fields, values, strict=True))
            key = row["document_id"]
            require(key and key not in seen, f"documents.tsv: duplicate or missing ID {key}")
            seen.add(key)
            for lang in languages:
                expected = shared.get(key, key + "/" + EDITIONS[lang.lower()])
                require(row[lang] == expected and expected in FILES,
                        f"documents.tsv: {key} {lang} route")
            for field in ("claims_or_input", "local_check"):
                require(not row[field] or row[field] in FILES, f"documents.tsv: {key} {field}")
        require({*shared, RANK.rstrip("/"), PAIRS.rstrip("/")} <= seen,
                "documents.tsv: missing entries")


def run_example(name):
    result = subprocess.run([sys.executable, "-I", "-B", name], cwd=ROOT,
                            text=True, encoding="utf-8", capture_output=True, timeout=30)
    if result.returncode:
        sys.stderr.write(result.stderr)
        raise SystemExit(f"{name} exited with {result.returncode}")
    return result.stdout, result.stderr


def examples():
    data = json.loads(read("examples/minimal/input.json"))
    require(data == {
        "similarity_to_A": {"B": 0.61, "C": 0.89},
        "complete": {"observed": ["B"], "complete": True},
        "partial": {"observed": ["B"], "complete": False},
    }, "minimal: inputs differ from the worked example")
    out, _ = run_example(SCRIPTS[0])
    require([json.loads(line) for line in out.splitlines()] == [
        {"nearest": ["C"], "links_from_A": {"B": "cited", "C": state}}
        for state in ("absent", "unknown")
    ], "minimal: check citation direction, ranking and coverage")
    print("minimal: A cites B, C leads, absent / unknown")

    _, report = run_example(SCRIPTS[1])
    for test in ("equal_errors_different_neighbors", "rank_after_averaging", "ties"):
        require(re.search(rf"^test_{test} .+ \.\.\. ok$", report, re.M),
                f"mean-and-rank: test_{test} did not pass")
    require(report.rstrip().endswith("\nOK"), "mean-and-rank: incomplete test run")
    print("mean-and-rank: errors, ranking and ties passed")

    out, _ = run_example(SCRIPTS[2])
    cells = [
        ["A", "3/5 (n=4)", "7/15 (n=3)", "4/5 (n=1)"],
        ["B", "1/2 (n=2)", "0 (n=1)", "NA (n=0)"],
        ["C", "1 (n=2)", "1 (n=1)", "NA (n=0)"],
    ]
    expected = [f"{case} all={a} off={b} drop={c}" for case, a, b, c in cells]
    require(out.splitlines() == expected, "shared-sentence: counts or means changed")
    print("shared-sentence: all nine counts and means reproduced")
    return cells


def links(source, text):
    """Resolve the inline Markdown links and explicit anchors used in this project."""
    targets = []
    for href in LINK.findall(text):
        url = urlsplit(href)
        if url.scheme == "https" and url.hostname:
            continue  # Never request a remote resource.
        require(href and not (url.scheme or url.netloc or url.query), f"{source}: invalid link")
        path = posixpath.normpath(posixpath.join(posixpath.dirname(source), url.path))
        if not url.path:
            path = source
        require(path in FILES, f"{source}: unresolved local file {path}")
        require(path not in MIRRORS, f"{source}: use a canonical English link for {path}")
        if url.fragment:
            require(path in SECTIONS and url.fragment in ANCHOR.findall(read(path)),
                    f"{source}: unresolved anchor in {path}")
        targets.append(href)
    return targets


def rows(text):
    lines = [line for line in text.splitlines() if line.startswith("|")]
    return [[cell.strip().strip("*").strip("`") for cell in line.strip("|").split("|")]
            for line in lines if not line.startswith("|---")]


def guides(lang, page, cells):
    root = read(page)
    refs = LINK.findall(root)
    index = page.replace("README", "INDEX")
    index_text = read(index)
    paths = set(LINK.findall(index_text))
    require(index in refs and "documents.tsv" in refs, f"{page}: index links")
    require(LINK.findall(index_text.splitlines()[2]) == INDEXES, f"{index}: language menu")
    require(set(INDEXES).union(SCRIPTS, {page, "documents.tsv", RANK + page, PAIRS + page}) <= paths,
            f"{index}: check language navigation, examples and return link")
    for repo in SIBLINGS:
        require(f"https://github.com/Metasociology/{repo}/blob/main/{page}" in refs,
                f"{page}: {repo} language route")
    for name in (RANK + page, PAIRS + page, "CITATION.cff", "RESEARCH.md#" + lang,
                 "docs/data.md#" + lang, "docs/methods.md#" + lang):
        require(name in refs, f"{page}: missing route to {name}")
    for base in ("", RANK, PAIRS):
        text = read(base + page)
        menu = text.splitlines()[2]
        # The ranking example may display its current edition as bold text.
        if base == RANK:
            menu = re.sub(r"\*\*[^*]+\*\*", f"[current]({page})", menu)
        require(LINK.findall(menu) == list(EDITIONS.values()), base + page + ": language menu")
        if base:
            require("../../" + page in LINK.findall(text), base + page + ": return link")
        for target in LINK.findall(text):
            if "#" in target:
                require(target.endswith("#" + lang), base + page + ": wrong language anchor")
    for command in (*SCRIPTS, "tools/check_public.py"):
        require(f"python -B {command}" in root, f"{page}: missing command for {command}")
    scores = root.replace(",", ".")
    require("A → B" in scores and re.search(r"0\.61(?!\d)[^\n]*0\.89(?!\d)", scores),
            f"{page}: check direction and similarity scores")

    rank = re.sub(r"0,(?=\d)", "0.", read(RANK + page))
    table = rows(rank)
    require(len(table) == 7 and table[1:3] == [
        ["A", "0.9", "0.5", "0.1", "0.5", "X", "+2"],
        ["B", "0.1", "0.5", "0.9", "0.5", "Z", "−3"],
    ] and table[4:6] == [
        ["(1, 0, 0)", "1", "0", "2/3", "X"],
        ["(0, 1, 0)", "0", "1", "2/3", "Y"],
    ] and table[6][1:] == ["1/2", "1/2", "2/3", "Z"], RANK + page + ": ranked examples")
    require("−0.5" in rank and "0.0986" in rank and "(p_X,p_Y,p_Z)=(1/2,1/2,0)" in rank,
            RANK + page + ": tie, absolute error or shares of first place")
    require(rows(read(PAIRS + page)) == [["case", "all", "off", "drop"], *cells],
            PAIRS + page + ": check means, denominators, zeros and NA")


def sections():
    for name in SECTIONS:
        text = read(name)
        require(LINK.findall(text.splitlines()[2]) == ["#" + lang for lang in EDITIONS],
                f"{name}: language menu")
        require(ANCHOR.findall(text) == list(EDITIONS), f"{name}: language anchors")
        for lang, body in zip(EDITIONS, ANCHOR.split(text)[2::2], strict=True):
            refs = LINK.findall(body)
            prefix = "../" if name.startswith("docs/") else ""
            require(prefix + EDITIONS[lang] in refs, f"{name}: {lang} return link")
            if name == "RESEARCH.md":
                require(re.findall(r"^### (\d+) ·", body, re.M) == ["04", "03", "02", "01"],
                        f"{name}: {lang} edition order")
                needed = {RANK + EDITIONS[lang], PAIRS + EDITIONS[lang],
                          "tools/check_public.py", ".github/workflows/public-checks.yml"}
                require(needed.union(SCRIPTS) <= set(refs), f"{name}: {lang} missing example or check")
                credit = body.partition("### CI · ")[2].partition("### 04 · ")[0]
                lines = [s for s in credit.splitlines() if s.startswith("OpenAI Codex")]
                require(len(lines) == 1 and lines[0] in read(EDITIONS[lang])
                        and "`gpt-6.3-astra` · `ultra`" in lines[0], f"{name}: {lang} CI credit")
            if name == "docs/data.md":
                require(all(key in body for key in ("absent", "unknown", "cited", "nearest")),
                        f"{name}: {lang} citation vocabulary")
            if name == "docs/methods.md":
                require(len(rows(body)) == 4 and "https://arxiv.org/abs/1511.07643" in refs
                        and any(h.startswith("https://github.com/allenai/SPECTER2/") for h in refs),
                        f"{name}: {lang} comparisons or references")


def main():
    for name in sorted(FILES):
        path = ROOT / name
        require(path.resolve() == path and path.is_file(), f"Missing or redirected file: {name}")
    catalogue()
    cells = examples()
    for lang, page in EDITIONS.items():
        guides(lang, page, cells)
    sections()
    require(read("CLAUDE.md").strip() == "@AGENTS.md", "Agent instructions link")
    citation = read("CITATION.cff").splitlines()
    require({'cff-version: 1.2.0', 'type: software', 'license: Apache-2.0',
             'repository-code: "https://github.com/Metasociology/black-box-et-al"'} <= set(citation),
            "Check citation metadata")
    n = sum(len(links(name, read(name))) for name in sorted(DOCUMENTS))
    print(f"Five editions, {len(DOCUMENTS)} documents, {n} local links, citation metadata passed")


if __name__ == "__main__":
    main()
