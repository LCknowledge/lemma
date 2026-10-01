#!/usr/bin/env python3
"""gen_citations.py — regenerate CITATIONS.md from source-node frontmatter.

CITATIONS.md is the single source of citable truth for this organization. Every
external claim in every artifact resolves to one entry here, and the entry is
generated from the node rather than retyped alongside it.

WHY THIS IS GENERATED. The hand-maintained citation registry in README.md reached
25 entries against 144 nodes and fell further behind on the day it was measured.
Every citation failure on record came from a representation drifting from the thing
it represents. One source, many derived views, verification by re-derivation.

TWO REVIEW GATES, per C.I.C. direction 9 September 2026:
  unverified     no agent has opened this source and judged it
  agent-verified an agent opened the source and judged it viewable and worth citing
  ratified       the C.I.C. has approved this entry for external use

BINDING: only a `ratified` entry may appear in an external artifact.

ARCHIVAL SNAPSHOTS (added 21 September 2026). A web-sourced entry with no
`cite_archived` snapshot is reported as a field gap, and gaps block ratification.
A fixed document cannot move under us; a web page can be revised by its publisher
with nobody noticing. See README.md, "Archival snapshots for web sources", for what
makes a snapshot qualify, including the test that actually fails: fetch the snapshot
and search it for the quoted text, because a JavaScript-rendered page can archive as
an empty shell that returns 200 and contains none of the words being cited.

Run: `python3 tools/gen_citations.py`   (add --strict to exit 1 on unverified entries)

Zero dependencies (stdlib only), so it stays runnable for the long haul.
"""
import os, re, sys
from collections import defaultdict

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(BASE, "sources")
OUT = os.path.join(BASE, "CITATIONS.md")

# Flat cite_* fields keep the existing single-line frontmatter parser working.
FIELDS = (
    "node", "cluster", "status", "source_type", "title", "author", "url",
    "date_published", "epistemic_status",
    "cite_authors", "cite_year", "cite_date", "cite_title", "cite_container",
    "cite_publisher", "cite_volume", "cite_pages", "cite_doi", "cite_identifier",
    "cite_type", "cite_status", "cite_provenance",
    "cite_archived", "cite_archived_date",
)

# source_type -> APA rendering form, used only when cite_type is absent.
TYPE_MAP = {
    "paper": "preprint", "article": "webpage", "org-site": "webpage",
    "scenario": "report", "reading-list": "webpage", "video": "webpage",
    "forecast": "report",
}
VALID_STATUS = ("unverified", "agent-verified", "ratified")


def parse_frontmatter(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    m = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return None
    fm = {}
    for line in m.group(1).splitlines():
        mm = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if mm and mm.group(1) in FIELDS:
            fm[mm.group(1)] = mm.group(2).strip().strip('"').strip()
    return fm


REF_KEYS = ("key", "authors", "year", "date", "title", "container", "publisher",
            "volume", "pages", "doi", "identifier", "type", "status", "url")


def parse_refs(path):
    """Harvest sources REFERENCED INSIDE a node's body from ```refs fenced blocks.

    A node is not one citation. A node's own subject is one citation, and every
    source it quotes or points to inside its body is also a citation. Both belong
    in the master list, so that everything the corpus references is citable.

    Format, one entry per `- key:` line, two-space indented continuation:

        ```refs
        - key: attestiv-us11120013
          authors: Bates, J. W., & Vekiarides, N.
          year: 2021
          title: Real time visual validation of digital content
          identifier: US 11,120,013 B2
          type: patent
          status: agent-verified
        ```
    """
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    refs, cur = [], None
    for block in re.findall(r"^```refs\n(.*?)^```", text, re.DOTALL | re.MULTILINE):
        for line in block.splitlines():
            m = re.match(r"^-\s+key:\s*(.+)$", line)
            if m:
                if cur:
                    refs.append(cur)
                cur = {"key": m.group(1).strip()}
                continue
            m = re.match(r"^\s+([a-z_]+):\s*(.*)$", line)
            if m and cur is not None and m.group(1) in REF_KEYS:
                cur[m.group(1)] = m.group(2).strip()
        if cur:
            refs.append(cur)
            cur = None
    return refs


def ref_to_entry(ref, node, path):
    """Normalize a body-referenced source into the same shape as a node entry."""
    gaps = []
    for req in ("authors", "title"):
        if not ref.get(req):
            gaps.append(f"{req} (missing)")
    year = ref.get("year") or "n.d."
    if not ref.get("year"):
        gaps.append("year (missing)")
    ctype = ref.get("type") or "webpage"
    if not ref.get("type"):
        gaps.append("type (assumed `webpage`)")
    status = ref.get("status", "unverified")
    if status not in VALID_STATUS:
        gaps.append(f"status (`{status}` invalid)")
        status = "unverified"
    if gaps and status == "ratified":
        gaps.append("RATIFIED BUT INCOMPLETE: ratification requires zero gaps")
        status = "agent-verified"
    return {
        "node": ref.get("key", "[no key]"), "_path": path, "_gaps": gaps,
        "_status": status, "_authors_display": ref.get("authors", "[author unknown]"),
        "_year": year, "_title": ref.get("title", "[title missing]"), "_type": ctype,
        "_cluster": "-", "_url": ref.get("url", ""),
        "_container": ref.get("container", ""), "_publisher": ref.get("publisher", ""),
        "_volume": ref.get("volume", ""), "_pages": ref.get("pages", ""),
        "_doi": ref.get("doi", ""), "_ident": ref.get("identifier", ""),
        "_date": ref.get("date", ""), "_provenance": "external",
        "_origin": "referenced", "_cited_by": [node],
    }


def sort_key(entry):
    """Alphabetical by the rendered author string, then year, then title."""
    return (entry["_authors_display"].lower(), entry["_year"], entry["_title"].lower())


def derive(fm, path):
    """Best-effort derivation. Never guesses author format: if cite_authors is
    absent the raw author string is carried through and the gap is recorded."""
    gaps = []
    node = fm.get("node") or os.path.basename(path)[:-3]

    # Authors. APA needs `Surname, F.` and the raw field is free text with roles
    # embedded, so we do not attempt to parse it.
    if fm.get("cite_authors"):
        authors = fm["cite_authors"]
    else:
        authors = fm.get("author", "").strip()
        if authors:
            gaps.append("cite_authors (raw `author` used; not APA-formatted)")
        else:
            authors, _ = "[author unknown]", gaps.append("cite_authors (no author field)")

    # Year.
    if fm.get("cite_year"):
        year = fm["cite_year"]
    else:
        dp = fm.get("date_published", "").strip()
        if re.match(r"^\d{4}", dp):
            year = dp[:4]
            if not re.match(r"^\d{4}-\d{2}-\d{2}$", dp):
                gaps.append("cite_year (derived from a partial date_published)")
        else:
            year, _ = "n.d.", gaps.append("cite_year (date_published is unknown)")

    title = fm.get("cite_title") or fm.get("title", "").strip()
    if not fm.get("cite_title") and title:
        gaps.append("cite_title (node `title` may carry our own framing)")
    if not title:
        gaps.append("cite_title (missing)")
        title = "[title missing]"

    ctype = fm.get("cite_type") or TYPE_MAP.get(fm.get("source_type", ""), "webpage")
    if not fm.get("cite_type"):
        gaps.append(f"cite_type (assumed `{ctype}` from source_type)")

    if not fm.get("cite_container") and ctype in ("journal", "webpage", "preprint"):
        gaps.append("cite_container (journal or site name)")
    if ctype == "preprint" and not fm.get("cite_identifier"):
        gaps.append("cite_identifier (arXiv/DOI)")
    if ctype == "patent" and not fm.get("cite_identifier"):
        gaps.append("cite_identifier (patent number)")

    # Archival snapshot for web sources. Adopted 21 September 2026 at C.I.C. direction.
    #
    # WHY THIS IS A GAP AND NOT A NICETY. A fixed document cannot move under us. A web
    # page can be revised or deleted, and a citation pointing at it then points at
    # nothing. The snapshot must be held by a third party, because a copy we host
    # proves what we read and proves nothing about what the page said. That is the
    # same distinction this organization makes about everything else: an assertion by
    # an interested party is worth less than a record anyone can check.
    #
    # WHY OMISSION IS CAUGHT AND A DECLARED LIMITATION IS NOT. Robots exclusions,
    # paywalls and publisher opt-outs are real and permanent. A node may record
    # `cite_archived: unavailable: <reason>`, and the README requires the reason to
    # also appear in `epistemic_status` where a human reads it. This check exists to
    # catch SILENCE, not to adjudicate a stated limitation, so a declared
    # unavailability satisfies the field and the reviewer sees the reason in the node.
    #
    # Gaps block ratification by the rule below, which is the intended enforcement:
    # a web-sourced entry cannot reach `ratified` while its referent can still be
    # edited by its publisher without anyone noticing.
    archived = fm.get("cite_archived", "").strip()
    is_web = ctype == "webpage"
    is_ours = fm.get("cite_provenance", "external") == "ours"
    has_url = bool(fm.get("url", "").strip())
    if is_web and has_url and not is_ours and not archived:
        gaps.append("cite_archived (web source with no third-party snapshot; "
                    "see README, Archival snapshots for web sources)")

    status = fm.get("cite_status", "unverified")
    if status not in VALID_STATUS:
        gaps.append(f"cite_status (`{status}` is not one of {'/'.join(VALID_STATUS)})")
        status = "unverified"
    # An entry with unresolved gaps can never be better than agent-verified.
    if gaps and status == "ratified":
        gaps.append("RATIFIED BUT INCOMPLETE: ratification requires zero gaps")
        status = "agent-verified"

    return {
        "node": node, "_path": path, "_gaps": gaps, "_status": status,
        "_authors_display": authors, "_year": year, "_title": title,
        "_type": ctype, "_cluster": fm.get("cluster", "?"),
        "_url": fm.get("url", "").strip(),
        "_container": fm.get("cite_container", ""),
        "_publisher": fm.get("cite_publisher", ""),
        "_volume": fm.get("cite_volume", ""),
        "_pages": fm.get("cite_pages", ""),
        "_doi": fm.get("cite_doi", ""),
        "_ident": fm.get("cite_identifier", ""),
        "_date": fm.get("cite_date", ""),
        "_provenance": fm.get("cite_provenance", "external"),
    }


def apa_intext_name(authors_display):
    """APA 7th in-text author element.

    One or two authors are named in full; three or more collapse to the first
    surname plus `et al.`. Written as its own function because the rule is easy
    to get subtly wrong and every entry in the reference list depends on it.

    Counting authors is the whole difficulty. `cite_authors` is stored in APA
    reference form, `Surname, F. M.`, joined by `, & `, so a bare comma split
    separates a person from their own initials, and a `, & ` split counts a
    four-author list as two. Neither is safe. Instead each *person* is matched
    directly as a surname followed by initials, which is what an APA author
    element always looks like. A corporate author has no initials, matches
    nothing, and is returned whole.
    """
    raw = (authors_display or "").strip()
    if not raw:
        return "Anonymous"

    person = re.compile(r"([^,;&]+?),\s*((?:[A-Z]\.[-\s]*)+)")
    people = [m.group(1).strip() for m in person.finditer(raw)]

    if not people:
        # Corporate or otherwise unstructured author. Use it as written, minus
        # any trailing list that a composite node may have carried in.
        return raw.split(";")[0].strip().rstrip(".").replace(", & ", " & ")
    if len(people) == 1:
        return people[0]
    if len(people) == 2:
        return f"{people[0]} & {people[1]}"
    return people[0] + " et al."


def render_apa(e):
    """Render an APA 7th reference. Fields that are absent are simply omitted,
    so an incomplete entry renders as a visibly incomplete reference rather than
    as a plausible-looking wrong one."""
    authors = e["_authors_display"].rstrip(".")
    datepart = e["_date"] if e["_date"] else e["_year"]
    out = f"{authors}. ({datepart})."
    t = e["_title"]
    if e["_type"] in ("journal",):
        out += f" {t}."
        if e["_container"]:
            out += f" *{e['_container']}*"
            if e["_volume"]:
                out += f", {e['_volume']}"
            if e["_pages"]:
                out += f", {e['_pages']}"
            out += "."
    elif e["_type"] in ("preprint",):
        out += f" *{t}*."
        if e["_ident"]:
            out += f" {e['_ident']}."
        elif e["_container"]:
            out += f" {e['_container']}."
    elif e["_type"] == "patent":
        out += f" *{t}*"
        if e["_ident"]:
            out += f" ({e['_ident']})"
        out += "."
        if e["_publisher"]:
            pub = e["_publisher"].rstrip()
            out += f" {pub}" if pub.endswith(".") else f" {pub}."
    elif e["_type"] == "standard":
        out += f" *{t}*"
        if e["_ident"]:
            out += f" ({e['_ident']})"
        out += "."
        if e["_publisher"]:
            pub = e["_publisher"].rstrip()
            out += f" {pub}" if pub.endswith(".") else f" {pub}."
    else:  # report, webpage, book
        out += f" *{t}*."
        if e["_container"]:
            out += f" {e['_container']}."
        if e["_publisher"] and e["_publisher"] != e["_container"]:
            pub = e["_publisher"].rstrip()
            out += f" {pub}" if pub.endswith(".") else f" {pub}."
    if e["_doi"]:
        # APA 7th: a DOI is rendered as a resolvable URL, never as a bare string.
        # Accepts either form in the node so a contributor cannot get it wrong.
        doi = e["_doi"].strip()
        if doi.lower().startswith("http"):
            out += f" {doi}"
        else:
            out += f" https://doi.org/{doi.lstrip('/')}"
    elif e["_url"]:
        out += f" {e['_url']}"
    return re.sub(r"\s+", " ", out).strip()


def main():
    strict = "--strict" in sys.argv
    entries = []
    for cluster in sorted(os.listdir(SRC)):
        cdir = os.path.join(SRC, cluster)
        if not os.path.isdir(cdir):
            continue
        for fn in sorted(os.listdir(cdir)):
            if not fn.endswith(".md"):
                continue
            p = os.path.join(cdir, fn)
            fm = parse_frontmatter(p)
            if not fm:
                print(f"  ! no frontmatter: {cluster}/{fn}", file=sys.stderr)
                continue
            rel = f"sources/{cluster}/{fn}"
            e = derive(fm, rel)
            e["_origin"] = "node"
            e["_cited_by"] = []
            entries.append(e)
            for ref in parse_refs(p):
                entries.append(ref_to_entry(ref, e["node"], rel))

    # Deduplicate by citation key. A node's own primary entry always wins over a
    # body reference to the same source, and every citing node is recorded.
    merged, collisions = {}, []
    for e in entries:
        k = e["node"]
        if k not in merged:
            merged[k] = e
            continue
        prev = merged[k]
        # Two DIFFERENT node files claiming one slug is a corpus-integrity defect,
        # not a merge. Never silently collapse them: a citation key that resolves
        # to two different sources is precisely the failure this file prevents.
        if prev["_origin"] == "node" and e["_origin"] == "node" and prev["_path"] != e["_path"]:
            collisions.append((k, prev["_path"], e["_path"]))
            continue
        keep = prev if prev["_origin"] == "node" else e
        drop = e if keep is prev else prev
        keep["_cited_by"] = sorted(set(keep.get("_cited_by", []) +
                                       drop.get("_cited_by", [])))
        merged[k] = keep
    entries = list(merged.values())
    for k, a, b in collisions:
        print(f"  !! DUPLICATE node slug `{k}`: {a} and {b}", file=sys.stderr)

    ours = [e for e in entries if e["_provenance"] == "ours"]
    composite = [e for e in entries if e["_provenance"] == "composite"]
    cites = [e for e in entries if e["_provenance"] not in ("ours", "composite")]
    cites.sort(key=sort_key)

    # Deterministic APA disambiguation: same author + same year gets a/b/c.
    groups = defaultdict(list)
    for e in cites:
        groups[(e["_authors_display"].lower(), e["_year"])].append(e)
    for g in groups.values():
        if len(g) > 1 and g[0]["_year"] != "n.d.":
            for i, e in enumerate(g):
                e["_year_suffix"] = chr(ord("a") + i) if i < 26 else f"_{i}"
        else:
            for e in g:
                e["_year_suffix"] = ""
    for e in cites:
        if e.get("_year_suffix"):
            e["_year"] = e["_year"] + e["_year_suffix"]

    counts = defaultdict(int)
    for e in cites:
        counts[e["_status"]] += 1

    o = []
    o.append("# CITATIONS — the single source of citable truth (GENERATED, do not hand-edit)\n")
    o.append("> **Regenerated by `tools/gen_citations.py` from source-node frontmatter.** "
             "Never edit this file: edit the node's `cite_*` fields and re-run. "
             "The README is the curated map, `INDEX.md` is the exhaustive node registry, "
             "and this is the reference list every artifact cites from.\n")
    o.append("\n## The binding rule\n")
    o.append("**Only a `ratified` entry may appear in an external artifact.** An artifact cites "
             "an entry by its **citation key**, which is the node slug and is permanent. "
             "Copy the APA reference from here rather than retyping it, and carry the key "
             "alongside it so any reader can trace the claim back to the captured source.\n")
    o.append("\n**Two review gates**, per C.I.C. direction, 9 September 2026:\n")
    o.append("| State | Meaning |")
    o.append("|---|---|")
    o.append("| `unverified` | **No agent has opened this source and judged it.** Carried over from existing frontmatter, or newly generated and not yet reviewed. |")
    o.append("| `agent-verified` | **An agent opened the source and judged it viewable and content-worthy for inclusion and consideration.** The landscape scanned. **It does not assert a field-by-field check of the bibliography**, which belongs to the ratification gate. |")
    o.append("| `ratified` | **Approved for external use.** Requires zero gaps **and ratification by the person working the material: complete record, link opens, source openly accessible, every quotation and reference matched to the source.** See `README.md`, What ratification actually requires. |")
    o.append("\n**Set the state in the node**, as `cite_status:`. A node claiming `ratified` while "
             "gaps remain is demoted to `agent-verified` by the generator and listed below, "
             "because a ratification that outruns its evidence is the failure this file exists to prevent.\n")

    o.append(f"\n## State of the list\n")
    o.append(f"**{len(cites)} citable entries** across {len(set(e['_cluster'] for e in cites))} clusters. "
             f"**{len(ours)} nodes are marked as ours** and {len(composite)} are composite; both are excluded from the reference list.\n")
    o.append("| State | Count |")
    o.append("|---|---|")
    for s in VALID_STATUS:
        o.append(f"| `{s}` | **{counts[s]}** |")
    total_gaps = sum(len(e["_gaps"]) for e in cites)
    o.append(f"\n**{total_gaps} field gaps across {sum(1 for e in cites if e['_gaps'])} entries.** "
             "Every one is listed in the ratification queue below, so the remaining work is "
             "countable rather than vague.\n")

    if collisions:
        o.append("\n---\n\n## 🚨 Integrity problems, fix before trusting this list\n")
        o.append("**Two different node files claim the same citation key.** The stability contract "
                 "in `README.md` says a `node:` slug is a permanent ID and is never reused. "
                 "**A key that resolves to two different sources is exactly the failure this file "
                 "exists to prevent**, so the generator refuses to merge them and lists them here "
                 "instead. **Only the first file's entry appears in the reference list.**\n")
        o.append("| Citation key | File kept | File dropped |")
        o.append("|---|---|---|")
        for k, a, b in collisions:
            o.append(f"| `{k}` | [{a}]({a}) | [{b}]({b}) |")
        o.append("\n**Resolution is the corpus owner's call, not the generator's.** Either the two "
                 "nodes are the same source and should be merged by hand, or they are different "
                 "and one must take a new slug. **`cluster` is immutable and first-capture wins**, "
                 "so a slug change is the usual answer.\n")

    o.append("\n---\n\n## Reference list, APA 7th\n")
    o.append("**Alphabetical by author, then year.** Disambiguation letters are computed, "
             "never hand-assigned.\n")
    o.append("| Citation key | APA reference | In-text | Where it lives | State |")
    o.append("|---|---|---|---|---|")
    for e in cites:
        intext = f"({apa_intext_name(e['_authors_display'])}, {e['_year']})"
        flag = "" if not e["_gaps"] else " ⚠"
        if e.get("_origin") == "node":
            where = f"own node ([`{e['_cluster']}`]({e['_path']}))"
        else:
            cb = ", ".join(f"`{n}`" for n in e.get("_cited_by", []))
            where = f"referenced in {cb}"
        o.append(f"| `{e['node']}` | {render_apa(e)} | {intext} | {where} | `{e['_status']}`{flag} |")

    o.append("\n---\n\n## Ratification queue\n")
    pending = [e for e in cites if e["_status"] != "ratified"]
    if not pending:
        o.append("**Empty. Every entry is ratified.**\n")
    else:
        o.append(f"**{len(pending)} entries are not yet ratified.** Each row names exactly what is "
                 "missing, so the work can be picked up in any order and by anyone.\n")
        o.append("**Prioritize by what artifacts actually cite**, not alphabetically.\n")
        o.append("| Citation key | State | What is missing |")
        o.append("|---|---|---|")
        for e in sorted(pending, key=lambda x: (-len(x["_gaps"]), x["node"])):
            gaps = "; ".join(e["_gaps"]) if e["_gaps"] else "nothing; needs C.I.C. ratification only"
            o.append(f"| [`{e['node']}`]({e['_path']}) | `{e['_status']}` | {gaps} |")

    if composite:
        o.append("\n---\n\n## Composite nodes, which cannot be a single citation\n")
        o.append("**These nodes batch several distinct sources into one capture.** A batched node "
                 "has no single author, year or URL, so forcing it into one APA reference produces "
                 "a plausible-looking wrong citation, which is worse than none.\n")
        o.append("**They are excluded from the reference list until they are either split into "
                 "one node per source, or given a `cite_*` block for the one source actually "
                 "cited.** Nothing in an external artifact may cite a composite node.\n")
        for e in sorted(composite, key=lambda x: x["node"]):
            o.append(f"- [`{e['node']}`]({e['_path']}) — {e['_title']}")

    if ours:
        o.append("\n---\n\n## Ours, and therefore not citable to anyone else\n")
        o.append("**Claim law: figures we derived ourselves get no external citation and must be "
                 "marked as ours wherever they appear.** These nodes are excluded from the "
                 "reference list above so that we can never cite ourselves as an outside source.\n")
        for e in sorted(ours, key=lambda x: x["node"]):
            o.append(f"- [`{e['node']}`]({e['_path']}) — {e['_title']}")

    o.append("\n---\n\n## How to add or fix an entry\n")
    o.append("1. **Open the source.** A citation is a claim that the source was opened, and "
             "`epistemic_status` in the node must already say what was actually read.\n"
             "2. **Fill the `cite_*` fields in the node**, not here. They are additive and optional; "
             "the schema in `README.md` is otherwise unchanged.\n"
             "3. **Set `cite_status: agent-verified`** once you have opened the source and judged it "
             "viewable and content-worthy for inclusion and consideration.\n"
             "4. **Re-run `python3 tools/gen_citations.py`.**\n"
             "5. **The joint review ratifies**, which is the only step an agent cannot do alone. "
             "**The field-by-field bibliographic check belongs to that gate**, because that is the "
             "gate deciding what may leave the building.\n")
    o.append("\n**Available fields:** `cite_authors` (APA form, `Surname, F.`, joined by `, & `) · "
             "`cite_year` · `cite_date` (`2026, March 17`, for a dated web source) · `cite_title` "
             "(the source's own title, without our framing) · `cite_container` (journal or site) · "
             "`cite_publisher` · `cite_volume` · `cite_pages` · `cite_doi` · `cite_identifier` "
             "(arXiv, patent or standard number) · `cite_type` "
             "(`journal`/`preprint`/`report`/`webpage`/`patent`/`standard`/`legal`/`book`) · "
             "`cite_status` · `cite_provenance` (`external` or `ours`).\n")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(o) + "\n")

    print(f"Wrote CITATIONS.md: {len(cites)} citable entries, {len(ours)} ours, "
          f"{counts['ratified']} ratified, {counts['agent-verified']} agent-verified, "
          f"{counts['unverified']} unverified, {total_gaps} gaps.")
    if strict and counts["unverified"]:
        print(f"STRICT: {counts['unverified']} unverified entries.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
