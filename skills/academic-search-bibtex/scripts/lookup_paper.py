"""Academic paper lookup and BibTeX verification utility.

Queries public academic APIs (arXiv, Crossref, Semantic Scholar) using only
the Python standard library to retrieve verified metadata and BibTeX entries,
and checks existing .bib files for citation integrity.
"""

from __future__ import annotations

import argparse
import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

USER_AGENT = "agent-context-research/1.0 (https://github.com/AI-Agent-Context/agent-context-research)"
ARXIV_NS = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}


def _ensure_utf8_stdout() -> None:
    """Configure UTF-8 output on Windows consoles to avoid encoding crashes."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def _build_ssl_context() -> ssl.SSLContext:
    """Build an SSL context using OS trust store or certifi when available."""
    try:
        import truststore  # type: ignore

        return truststore.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    except ImportError:
        pass
    try:
        import certifi  # type: ignore

        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


def _http_get(url: str, accept: str = "application/json", timeout: int = 20, retries: int = 2) -> str:
    """Perform an HTTP GET request with polite retries and Windows-safe TLS."""
    req = urllib.request.Request(
        url,
        headers={"User-Agent": USER_AGENT, "Accept": accept},
    )
    ctx = _build_ssl_context()
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as exc:
            if exc.code in (429, 503) and attempt < retries:
                time.sleep(1.5 * (attempt + 1))
                continue
            raise
    raise RuntimeError(f"Failed to fetch {url}")


def _sanitize_key(first_author: str, year: str, title: str) -> str:
    """Build a deterministic, clean BibTeX key such as smith2024attention."""
    surname = re.sub(r"[^a-zA-Z]", "", first_author.split()[-1] if first_author else "anon").lower()
    words = [w.lower() for w in re.findall(r"[a-zA-Z0-9]+", title or "") if len(w) > 3]
    stop = {"with", "from", "that", "this", "using", "toward", "towards", "based", "study"}
    keyword = next((w for w in words if w not in stop), words[0] if words else "paper")
    year_clean = re.sub(r"[^0-9]", "", year or "")[:4] or "nodate"
    return f"{surname or 'anon'}{year_clean}{keyword}"


def _clean_whitespace(text: str | None) -> str:
    """Collapse internal newlines and repeated spaces."""
    return re.sub(r"\s+", " ", (text or "").strip())


def _normalize_title(text: str) -> str:
    """Normalize a title for fuzzy equality comparisons."""
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def fetch_crossref_bibtex(doi: str) -> str | None:
    """Fetch official BibTeX for a DOI via Crossref content negotiation."""
    encoded = urllib.parse.quote(doi.strip(), safe="")
    url = f"https://api.crossref.org/works/{encoded}/transform/application/x-bibtex"
    try:
        bib = _http_get(url, accept="application/x-bibtex")
        return bib.strip() if "@" in bib else None
    except urllib.error.URLError:
        return None


def _crossref_item_to_record(item: dict[str, Any], with_bibtex: bool = False) -> dict[str, Any]:
    """Convert a Crossref JSON work item into a normalized paper dictionary."""
    titles = item.get("title") or []
    title = _clean_whitespace(titles[0]) if titles else ""
    authors_raw = item.get("author") or []
    authors = [
        " ".join(part for part in [a.get("given", ""), a.get("family", "")] if part).strip()
        for a in authors_raw
    ]
    date_parts = (
        (item.get("published-print") or {}).get("date-parts")
        or (item.get("published-online") or {}).get("date-parts")
        or (item.get("issued") or {}).get("date-parts")
        or [[None]]
    )
    year = str(date_parts[0][0]) if date_parts and date_parts[0] and date_parts[0][0] else ""
    containers = item.get("container-title") or []
    venue = _clean_whitespace(containers[0]) if containers else ""
    doi = item.get("DOI", "")
    record: dict[str, Any] = {
        "source": "crossref",
        "title": title,
        "authors": authors,
        "year": year,
        "venue": venue,
        "doi": doi,
        "url": item.get("URL", f"https://doi.org/{doi}" if doi else ""),
    }
    if with_bibtex and doi:
        record["bibtex"] = fetch_crossref_bibtex(doi) or _format_fallback_bibtex(record)
    return record


def _format_fallback_bibtex(record: dict[str, Any]) -> str:
    """Format a fallback BibTeX entry when an API does not provide raw BibTeX."""
    authors = record.get("authors") or []
    author_str = " and ".join(authors) if authors else "Unknown"
    key = _sanitize_key(authors[0] if authors else "anon", record.get("year", ""), record.get("title", ""))
    entry_type = "article" if record.get("venue") else "misc"
    lines = [
        f"@{entry_type}{{{key},",
        f"  title = {{{record.get('title', '')}}},",
        f"  author = {{{author_str}}},",
        f"  year = {{{record.get('year', '')}}},",
    ]
    if record.get("venue"):
        lines.append(f"  journal = {{{record['venue']}}},")
    if record.get("arxiv_id"):
        lines.append(f"  eprint = {{{record['arxiv_id']}}},")
        lines.append("  archivePrefix = {arXiv},")
        if record.get("primary_category"):
            lines.append(f"  primaryClass = {{{record['primary_category']}}},")
    if record.get("doi"):
        lines.append(f"  doi = {{{record['doi']}}},")
    if record.get("url"):
        lines.append(f"  url = {{{record['url']}}},")
    lines[-1] = lines[-1].rstrip(",")
    lines.append("}")
    return "\n".join(lines)


def search_crossref(query: str, limit: int = 5, with_bibtex: bool = False) -> list[dict[str, Any]]:
    """Search Crossref works by free-text query."""
    params = urllib.parse.urlencode({"query": query, "rows": limit})
    data = json.loads(_http_get(f"https://api.crossref.org/works?{params}"))
    items = (data.get("message") or {}).get("items") or []
    return [_crossref_item_to_record(item, with_bibtex=with_bibtex) for item in items]


def lookup_doi(doi: str) -> dict[str, Any]:
    """Fetch verified metadata and BibTeX for a specific DOI."""
    encoded = urllib.parse.quote(doi.strip(), safe="")
    data = json.loads(_http_get(f"https://api.crossref.org/works/{encoded}"))
    return _crossref_item_to_record(data["message"], with_bibtex=True)


def _parse_arxiv_feed(xml_text: str, with_bibtex: bool = False) -> list[dict[str, Any]]:
    """Parse an arXiv Atom feed into normalized paper dictionaries."""
    root = ET.fromstring(xml_text)
    records: list[dict[str, Any]] = []
    for entry in root.findall("atom:entry", ARXIV_NS):
        raw_id = _clean_whitespace(entry.findtext("atom:id", default="", namespaces=ARXIV_NS))
        arxiv_id = raw_id.rsplit("/abs/", 1)[-1]
        arxiv_id_clean = re.sub(r"v\d+$", "", arxiv_id)
        title = _clean_whitespace(entry.findtext("atom:title", default="", namespaces=ARXIV_NS))
        authors = [
            _clean_whitespace(a.findtext("atom:name", default="", namespaces=ARXIV_NS))
            for a in entry.findall("atom:author", ARXIV_NS)
        ]
        published = _clean_whitespace(entry.findtext("atom:published", default="", namespaces=ARXIV_NS))
        year = published[:4] if len(published) >= 4 else ""
        doi_el = entry.find("arxiv:doi", ARXIV_NS)
        doi = _clean_whitespace(doi_el.text) if doi_el is not None else ""
        cat_el = entry.find("arxiv:primary_category", ARXIV_NS)
        primary_cat = cat_el.attrib.get("term", "") if cat_el is not None else ""
        record: dict[str, Any] = {
            "source": "arxiv",
            "title": title,
            "authors": authors,
            "year": year,
            "venue": f"arXiv preprint arXiv:{arxiv_id_clean}",
            "arxiv_id": arxiv_id_clean,
            "primary_category": primary_cat,
            "doi": doi,
            "url": f"https://arxiv.org/abs/{arxiv_id_clean}",
            "pdf_url": f"https://arxiv.org/pdf/{arxiv_id_clean}.pdf",
        }
        if with_bibtex:
            record["bibtex"] = _format_fallback_bibtex(record)
        records.append(record)
    return records


def search_arxiv(query: str, limit: int = 5, with_bibtex: bool = False) -> list[dict[str, Any]]:
    """Search arXiv preprints by query string."""
    params = urllib.parse.urlencode({"search_query": f"all:{query}", "start": 0, "max_results": limit})
    xml_text = _http_get(f"https://export.arxiv.org/api/query?{params}", accept="application/atom+xml")
    return _parse_arxiv_feed(xml_text, with_bibtex=with_bibtex)


def lookup_arxiv(arxiv_id: str) -> dict[str, Any] | None:
    """Resolve a specific arXiv ID such as 2305.10601."""
    clean_id = arxiv_id.strip().removeprefix("arXiv:").removeprefix("arxiv:")
    params = urllib.parse.urlencode({"id_list": clean_id})
    xml_text = _http_get(f"https://export.arxiv.org/api/query?{params}", accept="application/atom+xml")
    items = _parse_arxiv_feed(xml_text, with_bibtex=True)
    return items[0] if items else None


def search_semantic_scholar(query: str, limit: int = 5, with_bibtex: bool = False) -> list[dict[str, Any]]:
    """Search Semantic Scholar Graph API (unauthenticated public endpoint)."""
    fields = "title,authors,year,venue,externalIds,citationCount,url,citationStyles"
    params = urllib.parse.urlencode({"query": query, "limit": limit, "fields": fields})
    data = json.loads(_http_get(f"https://api.semanticscholar.org/graph/v1/paper/search?{params}"))
    records: list[dict[str, Any]] = []
    for item in data.get("data") or []:
        ext = item.get("externalIds") or {}
        authors = [a.get("name", "") for a in (item.get("authors") or []) if a.get("name")]
        record: dict[str, Any] = {
            "source": "semantic_scholar",
            "title": _clean_whitespace(item.get("title")),
            "authors": authors,
            "year": str(item.get("year") or ""),
            "venue": _clean_whitespace(item.get("venue")),
            "doi": ext.get("DOI", ""),
            "arxiv_id": ext.get("ArXiv", ""),
            "citation_count": item.get("citationCount"),
            "url": item.get("url", ""),
        }
        if with_bibtex:
            bib = ((item.get("citationStyles") or {}).get("bibtex") or "").strip()
            record["bibtex"] = bib or _format_fallback_bibtex(record)
        records.append(record)
    return records


def _parse_bib_entries(bib_text: str) -> list[dict[str, str]]:
    """Extract key, title, doi, eprint, and year from a .bib file."""
    entries: list[dict[str, str]] = []
    chunks = re.split(r"(?=@\w+\s*\{)", bib_text)
    for chunk in chunks:
        header = re.match(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", chunk)
        if not header:
            continue
        entry: dict[str, str] = {"type": header.group(1).lower(), "key": header.group(2)}
        for field in ("title", "doi", "eprint", "year", "url"):
            match = re.search(
                rf"(?is)\b{field}\s*=\s*(?:\{{((?:[^{{}}]|\{{[^{{}}]*\}})*)\}}|\"([^\"]*)\")",
                chunk,
            )
            if match:
                val = match.group(1) if match.group(1) is not None else match.group(2)
                entry[field] = _clean_whitespace(re.sub(r"[{}]", "", val))
        entries.append(entry)
    return entries


def verify_bib_file(bib_path: Path) -> list[dict[str, Any]]:
    """Verify each BibTeX entry against Crossref, arXiv, or Crossref title search."""
    entries = _parse_bib_entries(bib_path.read_text(encoding="utf-8", errors="replace"))
    results: list[dict[str, Any]] = []
    for entry in entries:
        key = entry["key"]
        title = entry.get("title", "")
        doi = entry.get("doi", "")
        eprint = entry.get("eprint", "")
        status = "UNVERIFIED"
        matched: dict[str, Any] | None = None
        note = ""

        try:
            if doi:
                matched = lookup_doi(doi)
                if not title or _normalize_title(title) == _normalize_title(matched.get("title", "")):
                    status = "VERIFIED"
                    note = f"DOI resolved: {doi}"
                else:
                    status = "MISMATCH"
                    note = f"DOI title mismatch: bib='{title}' vs crossref='{matched.get('title', '')}'"
            elif eprint:
                matched = lookup_arxiv(eprint)
                if matched and (
                    not title or _normalize_title(title) == _normalize_title(matched.get("title", ""))
                ):
                    status = "VERIFIED"
                    note = f"arXiv resolved: {eprint}"
                elif matched:
                    status = "MISMATCH"
                    note = f"arXiv title mismatch: bib='{title}' vs arxiv='{matched.get('title', '')}'"
            elif title:
                candidates = search_crossref(title, limit=3, with_bibtex=False)
                norm_target = _normalize_title(title)
                exact = next((c for c in candidates if _normalize_title(c.get("title", "")) == norm_target), None)
                if exact:
                    status = "VERIFIED"
                    matched = exact
                    note = f"Exact Crossref title match (DOI: {exact.get('doi') or 'none'})"
                else:
                    note = "No exact DOI/arXiv/title match found"
            else:
                note = "Entry lacks title, doi, and eprint"
        except (urllib.error.URLError, KeyError, json.JSONDecodeError) as exc:
            status = "ERROR"
            note = str(exc)

        results.append(
            {
                "key": key,
                "status": status,
                "title": title,
                "note": note,
                "matched_doi": (matched or {}).get("doi", ""),
                "matched_url": (matched or {}).get("url", ""),
            }
        )
    return results


def main() -> int:
    """CLI entry point."""
    _ensure_utf8_stdout()
    parser = argparse.ArgumentParser(description="Search papers and verify BibTeX via academic APIs.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="Search papers by topic/title query")
    p_search.add_argument("query", help="Search query string")
    p_search.add_argument("--source", choices=["all", "arxiv", "crossref", "s2"], default="all")
    p_search.add_argument("--limit", type=int, default=3)
    p_search.add_argument("--bibtex", action="store_true", help="Include BibTeX entries")

    p_doi = sub.add_parser("doi", help="Lookup a paper by exact DOI and emit BibTeX")
    p_doi.add_argument("doi", help="DOI string (e.g. 10.1145/3292500.3330919)")

    p_arxiv = sub.add_parser("arxiv", help="Lookup a paper by exact arXiv ID and emit BibTeX")
    p_arxiv.add_argument("arxiv_id", help="arXiv ID (e.g. 1706.03762)")

    p_verify = sub.add_parser("verify-bib", help="Verify all entries in a .bib file")
    p_verify.add_argument("bib_file", type=Path, help="Path to .bib file")

    args = parser.parse_args()

    if args.command == "search":
        combined: list[dict[str, Any]] = []
        errors: list[str] = []
        sources = (
            [("arxiv", search_arxiv), ("crossref", search_crossref), ("s2", search_semantic_scholar)]
            if args.source == "all"
            else [
                (
                    args.source,
                    {"arxiv": search_arxiv, "crossref": search_crossref, "s2": search_semantic_scholar}[
                        args.source
                    ],
                )
            ]
        )
        for name, fn in sources:
            try:
                combined.extend(fn(args.query, limit=args.limit, with_bibtex=args.bibtex))
            except (urllib.error.URLError, json.JSONDecodeError, ET.ParseError) as exc:
                errors.append(f"{name}: {exc}")
        print(json.dumps({"results": combined, "errors": errors}, indent=2, ensure_ascii=False))
        return 0 if combined or not errors else 1

    if args.command == "doi":
        record = lookup_doi(args.doi)
        print(json.dumps(record, indent=2, ensure_ascii=False))
        return 0

    if args.command == "arxiv":
        record = lookup_arxiv(args.arxiv_id)
        if not record:
            print(json.dumps({"error": f"arXiv ID not found: {args.arxiv_id}"}), file=sys.stderr)
            return 1
        print(json.dumps(record, indent=2, ensure_ascii=False))
        return 0

    if args.command == "verify-bib":
        if not args.bib_file.exists():
            print(f"File not found: {args.bib_file}", file=sys.stderr)
            return 1
        report = verify_bib_file(args.bib_file)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        has_issues = any(r["status"] in ("MISMATCH", "UNVERIFIED", "ERROR") for r in report)
        return 1 if has_issues else 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
