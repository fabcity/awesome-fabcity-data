#!/usr/bin/env python3
"""Copy the figures cities send from Airtable into observations/, one way.

    python scripts/copy_figures.py --plan                     # what would change, and what is skipped and why
    python scripts/copy_figures.py --check                    # exit 1 when observations/ differs from Airtable
    python scripts/copy_figures.py --write                    # write the files
    python scripts/copy_figures.py --check --file-sources     # once the gates pass: file each new source as an issue
    python scripts/copy_figures.py --plan --records rows.json # records from a file, no network
    python scripts/copy_figures.py --write --prune            # also drop figures whose record is not in the listing

A figure's home is the Airtable table `City figures`, filled through the form "Send a figure"
(docs/airtable.md). This reads that table and nothing else, and never writes to it. Change a figure
in Airtable, never in the file.

A run adds figures and replaces them (same place, reading, year, district, breakdown and unit, so the two
parts of a reading, and the rows of a table, all stay; the later one wins). `breakdown` names one row of a
reading sent as a table, such as an activity code in R6 or a kind of material in R13.
It takes a figure out of observations/ only when a record in the listing takes it back: the team
marked the record `needs a fix`, or the city has not said yes to publishing it, even when that
record is skipped for another reason. A figure sent after that record stays. A figure whose record
is not in the listing stays where it is, so a partial --records listing cannot empty the folder.
--prune is the explicit exception: observations/ then holds exactly what the listing produces.

What goes out, and what stays in Airtable:

    may_publish yes, a value      `candidate`, or `live` once the team sets state `checked`
    may_publish no, ask or empty  `held`, with no value, no source and no terms, not_held or not
    may_publish yes, not_held     `not-held`, with no value
    sent_by (the person's name)   never; the file carries `sent_by_role`, or `not given`
    state `needs a fix`           nothing

A `held` or `not-held` answer with no year is the answer for the year it was sent. A figure with a
value needs its year. A figure with a value and empty terms is written with terms `not stated`. A
held or not-held answer gives way to a figure with a value sent later for the same year, district and
breakdown; one with no breakdown gives way to a value in any breakdown.

A record is skipped, with a reason printed, when its place is in neither places.yaml nor
fictional.yaml, when the `fictional` box disagrees with the place, when its reading is not one of
R1 to R14, when any text that would be published (unit, district, breakdown, source name, terms, role, checked
by, and the login, query or fragment of the source URL), or the sender's name, looks like an email
address or phone number, when a value comes with no
source, or when the figure would not pass schema/observation.schema.json. Reasons name the
Airtable record and the field, never what the person typed, and never a place that looks like an
email address or a phone number.

--records takes a JSON list of records in Airtable's REST shape, keyed by field name:
[{"id": "rec…", "createdTime": "…", "fields": {"place": "bali", "reading_id": ["R1"], …}}].
Without it the table is read over the REST API with the token in AIRTABLE_TOKEN (sync_airtable._req).
`createdTime` is the day a figure was sent; the later of two figures for the same place, reading,
year, district, breakdown and unit replaces the earlier one here, and Airtable keeps both. Two sent at the same
instant are ordered by record id. A run by hand reads an export of the whole table: a withdrawal
counts only while its record is in the listing, and the file keeps the day a figure was sent, not
the hour.

--file-sources goes with --write or --check, never with --plan; with --check it files nothing when
observations/ is behind. It opens a `source: <id>` issue, with `gh`, for each published figure
that survives the merge and the withdrawals, whose source_url no entry in data/ holds as `url` or `api`, unless an issue with that title already
exists (open or closed), so a daily run never files a source twice. source-to-pr.yml turns the
issue into a `candidate` entry. A fictional place never files a source.
"""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import unquote, urlsplit

import jsonschema
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from source_from_issue import FIELDS, entry_slug  # noqa: E402
from sync_airtable import API, BASE, PAUSE, _req  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TABLE = os.environ.get("AIRTABLE_FIGURES_TABLE", "tblgsmFzzFYy0iCbC")   # City figures
SCHEMA = jsonschema.Draft202012Validator(
    json.loads((ROOT / "schema" / "observation.schema.json").read_text(encoding="utf-8")))
# One copy of the rule: the schema's own pattern for an email address or a phone number.
CONTACT = re.compile(SCHEMA.schema["$defs"]["plain"]["not"]["pattern"])
SLUG = re.compile(r"^[a-z0-9-]+$")
TEXT = ("unit", "district", "breakdown", "source_name", "terms", "sent_by_role", "checked_by")
KEYS = ("year", "state", "value", "unit", "district", "breakdown", "source_url", "source_name", "terms",
        "sent_by_role", "sent_on", "checked_by", "checked_on")
HEADER = "# Copied from Airtable `City figures` by scripts/copy_figures.py. Change a figure there, not here.\n"
# Known open licences, matched loosely: lowercased, everything but letters and digits dropped, then
# looked for anywhere in the terms. ponytail: a phrase like "not public domain" still matches; a
# person reads every filed source before it merges.
OPEN = ("ccby40", "ccbysa40", "cc0", "creativecommonsattribution40", "creativecommonsattributionsharealike40",
        "odbl", "opendatabaselicen", "ogluk", "opengovernmentlicen", "pddl", "publicdomain")


def _places(path: Path) -> dict[str, str]:
    doc = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return {p["slug"]: p.get("name", p["slug"]) for p in doc.get("places", [])}


PLACES = _places(ROOT / "places.yaml")
FICTIONAL = _places(ROOT / "fictional.yaml")


def _text(v) -> str:
    return " ".join(str(v or "").split())


def _year(v):
    return int(v) if isinstance(v, float) and v.is_integer() else v


def _url_has_contact(url: str) -> bool:
    """Contact details in a URL's login, query or fragment. The path is not read: a long number there
    is a dataset id. ponytail: a query holding a 9-digit id is refused too; the reason says which field."""
    u = urlsplit(url)
    return "@" in u.netloc or bool(CONTACT.search(unquote(f"{u.query} {u.fragment}")))


def _consents(f: dict) -> bool:
    return _text(f.get("may_publish")).lower() == "yes"


def _year_of(rec: dict):
    """The record's year. An answer with no number (held or not-held) and no year is the answer for
    the year it was sent; a figure with a value keeps no year and is skipped for it."""
    f, sent = rec.get("fields", {}), str(rec.get("createdTime", ""))[:4]
    year = _year(f.get("year"))
    if year is None and (not _consents(f) or f.get("not_held")) and sent.isdigit():
        return int(sent)
    return year


def _key_of(rec: dict, places: set[str], fictional: set[str], readings: set[str]):
    """(file, year, district, breakdown) a record speaks for; a withdrawal ignores unit, so unit is not in it, or None when its place or reading is not known."""
    f = rec.get("fields", {})
    place = _text(f.get("place")).lower()
    ids = f.get("reading_id") or []
    ids = [_text(i) for i in (ids if isinstance(ids, list) else [ids])]
    if (place in places or place in fictional) and len(ids) == 1 and ids[0] in readings:
        return f"observations/{place}/{ids[0]}.yaml", _year_of(rec), _text(f.get("district")), _text(f.get("breakdown"))
    return None


def figure(rec: dict, places: set[str], fictional: set[str], readings: set[str]):
    """(place, reading, figure) for one Airtable record, or the reason it is skipped."""
    f = rec.get("fields", {})
    place = _text(f.get("place")).lower()
    ids = f.get("reading_id") or []
    ids = [_text(i) for i in (ids if isinstance(ids, list) else [ids])]
    # The reason is printed in a public pull request: a place that looks like contact details is never repeated.
    shown = place if SLUG.match(place) and not CONTACT.search(place) else "place?"
    year = _year(f.get("year"))
    who = f"{rec.get('id', 'a record')} ({shown} {'/'.join(ids) or 'reading?'} {year if isinstance(year, int) else 'year?'})"

    if place not in places and place not in fictional:
        if shown == "place?":
            return f"{who}: a record with an unknown place, in neither places.yaml nor fictional.yaml"
        return f"{who}: place {place!r} is in neither places.yaml nor fictional.yaml"
    if bool(f.get("fictional")) != (place in fictional):
        return f"{who}: the `fictional` box is {'ticked' if f.get('fictional') else 'empty'}, and {place} " \
               f"{'is' if place in fictional else 'is not'} in fictional.yaml"
    if len(ids) != 1 or ids[0] not in readings:
        return f"{who}: the reading must be one of R1 to R14"
    state = _text(f.get("state")).lower() or "sent"
    if state == "needs a fix":
        return f"{who}: the team marked it `needs a fix`"
    if state not in ("sent", "copied", "checked"):
        return f"{who}: `state` is not one of sent, needs a fix, copied, checked"
    # The form does not require a role and the schema does, so an empty one is said to be empty.
    fig = {"year": _year_of(rec), "district": _text(f.get("district")), "breakdown": _text(f.get("breakdown")),
           "sent_by_role": _text(f.get("sent_by_role")) or "not given",
           "sent_on": str(rec.get("createdTime", ""))[:10]}
    if not _consents(f):
        fig["state"] = "held"        # "we do not hold it" is also an answer the city has not released
    elif f.get("not_held"):
        fig["state"] = "not-held"
    else:
        if f.get("value") is None:
            return f"{who}: may be published but has no value"
        if not (_text(f.get("source_url")) or _text(f.get("source_name"))):
            return f"{who}: a value with no source (neither source_url nor source_name)"
        live = state == "checked"
        fig.update(state="live" if live else "candidate", value=f["value"], unit=_text(f.get("unit")),
                   source_url=_text(f.get("source_url")), source_name=_text(f.get("source_name")),
                   terms=str(f.get("terms") or "").strip() or "not stated",
                   checked_by=_text(f.get("checked_by")) if live else "",
                   checked_on=_text(f.get("checked_on")) if live else "")
    fig = {k: fig[k] for k in KEYS if fig.get(k) not in (None, "")}
    # Every text that would be published, and the name, which never is: no contact details.
    for key in ("sent_by", *TEXT):
        if CONTACT.search(_text(f.get(key) if key == "sent_by" else fig.get(key))):
            return f"{who}: `{key}` looks like it holds an email address or a phone number"
    if _url_has_contact(fig.get("source_url", "")):
        return f"{who}: `source_url` looks like it holds an email address or a phone number"

    doc = {"place": place, "reading": ids[0], "figures": [fig]}
    errors = sorted(SCHEMA.iter_errors(doc), key=lambda e: list(e.path))
    if errors:
        # Never err.message for anything but `required`: it repeats the value back.
        e = errors[0]
        at = ".".join(str(p) for p in list(e.path)[2:]) or "the figure"
        return f"{who}: does not fit schema/observation.schema.json, " + (
            e.message if e.validator == "required" else f"{at} fails `{e.validator}`")
    return place, ids[0], fig


def _withdrawn_on(taken: dict, key: tuple) -> str:
    """The latest take-back for (file, year, district, breakdown). One with no breakdown speaks for
    the whole year and district, so it takes back every row of a table."""
    return max(taken.get(key, ""), taken.get((*key[:3], ""), ""))


def _drop_answered(figs: list[dict]) -> list[dict]:
    """A held or not-held answer gives way to a figure with a value for the same year, district and
    breakdown, in any unit, sent the same day or later: the city asked, then said yes. An answer with
    no breakdown gives way to a value in any breakdown."""
    valued: dict[tuple, str] = {}
    for f in figs:
        if "value" in f:
            for k in ((f.get("year"), f.get("district", ""), f.get("breakdown", "")),
                      (f.get("year"), f.get("district", ""), None)):
                valued[k] = max(valued.get(k, ""), str(f.get("sent_on")))
    return [f for f in figs if "value" in f or str(f.get("sent_on")) > valued.get(
        (f.get("year"), f.get("district", ""), f.get("breakdown") or None), "")]


def to_observations(records: list[dict], places: set[str], fictional: set[str],
                    readings: set[str]) -> tuple[dict[str, dict], list[str]]:
    """Airtable records -> {"observations/{place}/{reading}.yaml": doc}, and the skip reasons."""
    latest, skips, withdrawn = {}, [], {}
    for rec in records:
        sent = str(rec.get("createdTime", ""))
        got = figure(rec, places, fictional, readings)
        # Skipped or not, a record without a yes, or marked `needs a fix`, takes back what was
        # published before it, whatever its unit.
        key = _key_of(rec, places, fictional, readings)
        f = rec.get("fields", {})
        if key and (not _consents(f) or _text(f.get("state")).lower() == "needs a fix"):
            withdrawn[key] = max(withdrawn.get(key, ""), sent)
        if isinstance(got, str):
            skips.append(got)
            continue
        place, reading, fig = got
        key = (f"observations/{place}/{reading}.yaml", fig["year"], fig.get("district", ""),
               fig.get("breakdown", ""), fig.get("unit", ""))
        order = (sent, str(rec.get("id", "")))     # sent at the same instant: the record id decides
        if key not in latest or order >= latest[key][0]:
            latest[key] = (order, place, reading, fig)

    docs: dict[str, dict] = {}
    for key in sorted(latest, key=lambda k: (k[0], str(k[1]), *k[2:])):
        (sent, _), place, reading, fig = latest[key]
        if "value" in fig and _withdrawn_on(withdrawn, key[:4]) >= sent:
            continue
        doc = docs.setdefault(key[0], {
            "place": place, "reading": reading, **({"fictional": True} if place in fictional else {}),
            "figures": []})
        doc["figures"].append(fig)
    for doc in docs.values():
        doc["figures"] = _drop_answered(doc["figures"])
    return docs, skips


def render(doc: dict) -> str:
    return HEADER + yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=1000)


def taken_back(records: list[dict], places: set[str], fictional: set[str],
               readings: set[str]) -> dict[tuple, str]:
    """{(file, year, district, breakdown): date} for each record in the listing that takes a figure back: the
    team marked it `needs a fix` (ruling 1), or the city has not said yes to publishing it. The date
    is the latest such record's; apply() drops a figure on disk sent on or before it."""
    out: dict[tuple, str] = {}
    for rec in records:
        f = rec.get("fields", {})
        key = _key_of(rec, places, fictional, readings)
        if key and (_text(f.get("state")).lower() == "needs a fix" or not _consents(f)):
            out[key] = max(out.get(key, ""), str(rec.get("createdTime", ""))[:10])
    return out


def _key(fig: dict) -> tuple:
    return fig.get("year"), fig.get("district", ""), fig.get("breakdown", ""), fig.get("unit", "")


def apply(docs: dict[str, dict], root: Path, write: bool, taken: dict | None = None,
          prune: bool = False) -> tuple[list[str], list[str], list[str]]:
    """Files to add, change and remove under root/observations/; with write, make it so.

    Without prune, each file keeps the figures on disk that the listing does not replace with a
    figure sent the same day or later, except those `taken` back (see taken_back()). A file goes
    only when no figure is left in it."""
    taken = taken or {}
    have = {p.relative_to(root).as_posix(): p.read_text(encoding="utf-8")
            for p in (root / "observations").rglob("*.yaml")}
    want = {}
    for p in sorted(set(docs) | set(have)):
        doc = docs.get(p)
        if p in have and not prune:
            old = yaml.safe_load(have[p]) or {}
            figs = {_key(f): f for f in old.get("figures", []) if str(f.get("sent_on")) > _withdrawn_on(taken, (p, *_key(f)[:3]))}
            for f in (doc or {}).get("figures", []):
                if _key(f) not in figs or f["sent_on"] >= str(figs[_key(f)].get("sent_on")):
                    figs[_key(f)] = f
            doc = {**(doc or old), "figures": [figs[k] for k in sorted(figs, key=lambda k: (str(k[0]), *k[1:]))]}
        if doc and doc["figures"]:
            want[p] = render({**doc, "figures": _drop_answered(doc["figures"])})
    add = sorted(set(want) - set(have))
    change = sorted(p for p in want if p in have and have[p] != want[p])
    gone = sorted(set(have) - set(want))
    if write:
        for p in add + change:
            (root / p).parent.mkdir(parents=True, exist_ok=True)
            (root / p).write_text(want[p], encoding="utf-8")
        for p in gone:
            (root / p).unlink()
            with contextlib.suppress(OSError):   # only when the place has no file left
                (root / p).parent.rmdir()
    return add, change, gone


def is_open(terms: str) -> bool:
    flat = re.sub(r"[^a-z0-9]", "", terms.lower())
    return any(o in flat for o in OPEN)


def source_issue(record: dict, reading: dict) -> tuple[str, str] | None:
    """The `source: <id>` issue for the source behind a published figure, in the shape
    source_from_issue.py parses. None for a fictional place, a figure that is not published, and a
    figure with no source_url. Whether data/ already holds the URL is the caller's question."""
    f = record.get("fields", {})
    place, url = _text(f.get("place")).lower(), _text(f.get("source_url"))
    if (place in FICTIONAL or f.get("fictional") or place not in PLACES or not url or f.get("not_held")
            or not _consents(f) or any(CONTACT.search(_text(f.get(k))) for k in ("source_name", "terms", "sent_by_role"))
            or _url_has_contact(url)):
        return None
    where, rid = PLACES[place], reading["id"]
    reading_name = reading["name"][0].lower() + reading["name"][1:]
    name = _text(f.get("source_name")) or reading["name"]
    if where.lower() not in name.lower():    # two places that name a source alike file two entries
        name = f"{name[:118 - len(where)]}, {where}"
    name = name[:120]
    terms = _text(f.get("terms")) or "not stated"
    pillar, scale = (p.lower() for p in reading["cells"][0].split("|"))
    tags = ["city-sent", f"reading-{rid.lower()}"] + ([] if is_open(terms) else ["cited-figure"])
    answers = {
        "name": name,
        "url": url,
        "description": f"{name}, the source {where} named for its figure on {reading_name}, "
                       f"reading {rid} of the Fab City Index."[:320],
        "cell": reading["cells"][0],
        "license": terms,
        "places": place,
        "tags": ", ".join(tags),
        "by": _text(f.get("sent_by_role")) or "role not given",
        "org": where,
        "notes": f"Filed from a figure sent through index.fab.city: {where}, reading {rid}, "
                 f"{f.get('year', 'no year given')}. Not yet verified by the Fab City team. Nobody has "
                 "opened the source, read its terms on the publisher's own page or checked the figure "
                 "against it.",
    }
    body = "\n\n".join(f"### {label}\n\n{answers.get(key) or '_No response_'}" for key, label in FIELDS.items())
    return f"source: {pillar}/{scale}/{entry_slug(name)}", body + "\n"


def held_urls() -> set[str]:
    out = set()
    for p in (ROOT / "data").rglob("*.yaml"):
        e = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        out |= {str(e[k]).rstrip("/") for k in ("url", "api") if e.get(k)}
    return out


def sources(records: list[dict], readings: dict[str, dict]) -> list[tuple[str, str]]:
    """One issue per new source behind a published figure, first figure first. Only a figure that
    survives the merge and the withdrawals counts: a replaced or taken-back figure files nothing."""
    held, seen, out = held_urls(), set(), []
    docs, _ = to_observations(records, set(PLACES), set(FICTIONAL), set(readings))
    kept = {(p, json.dumps(f, sort_keys=True)) for p, d in docs.items() for f in d["figures"]}
    for rec in records:
        got = figure(rec, set(PLACES), set(FICTIONAL), set(readings))
        if isinstance(got, str) or got[2]["state"] not in ("candidate", "live"):
            continue
        if (f"observations/{got[0]}/{got[1]}.yaml", json.dumps(got[2], sort_keys=True)) not in kept:
            continue
        issue = source_issue(rec, readings[got[1]])
        url = _text(rec["fields"].get("source_url")).rstrip("/")
        if issue and url not in held and issue[0] not in seen and url not in seen:
            seen |= {issue[0], url}
            out.append(issue)
    return out


def file_sources(issues: list[tuple[str, str]]) -> None:
    for title, body in issues:
        found = subprocess.run(
            ["gh", "issue", "list", "--state", "all", "--limit", "100", "--search", f'in:title "{title}"',
             "--json", "title", "--jq", ".[].title"],
            capture_output=True, text=True, check=True).stdout.splitlines()
        if title in found:
            print(f"  = {title}: an issue already exists")
            continue
        subprocess.run(["gh", "issue", "create", "--title", title, "--body-file", "-"],
                       input=body, text=True, check=True)
        print(f"  + {title}: filed")


def fetch_records() -> list[dict]:
    """Every record in City figures, over REST. GET only."""
    url = f"{API}/{BASE}/{TABLE}"
    out, offset = [], None
    while True:
        page = _req("GET", url + (f"?offset={offset}" if offset else ""))
        out += page.get("records", [])
        offset = page.get("offset")
        if not offset:
            return out
        time.sleep(PAUSE)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group(required=True)
    for m in ("--plan", "--check", "--write"):
        mode.add_argument(m, action="store_true")
    ap.add_argument("--records", help="a JSON list of records in Airtable's REST shape, read instead of Airtable")
    ap.add_argument("--file-sources", action="store_true", help="open a `source:` issue for each new source")
    ap.add_argument("--prune", action="store_true",
                    help="also remove figures whose record is not in the listing; observations/ then matches it exactly")
    a = ap.parse_args(argv)
    if a.file_sources and a.plan:
        ap.error("--file-sources goes with --write or --check: a plan files nothing")

    if a.records:
        records = json.loads(Path(a.records).read_text(encoding="utf-8"))
        if isinstance(records, dict):
            records = records.get("records")
        if not isinstance(records, list):     # an error object is not an empty listing
            ap.error("--records must hold a list of records, or an object whose `records` is a list")
    else:
        records = fetch_records()
    readings = {r["id"]: r for r in yaml.safe_load((ROOT / "readings.yaml").read_text(encoding="utf-8"))["readings"]}
    docs, skips = to_observations(records, set(PLACES), set(FICTIONAL), set(readings))
    taken = taken_back(records, set(PLACES), set(FICTIONAL), set(readings))
    add, change, gone = apply(docs, ROOT, write=a.write, taken=taken, prune=a.prune)

    figures = sum(len(d["figures"]) for d in docs.values())
    print(f"{len(records)} records in City figures -> {figures} figures in {len(docs)} files under observations/")
    print(f"  {len(add)} to add, {len(change)} to change, {len(gone)} to remove"
          f"{' (--prune)' if a.prune else ''}.")
    for sign, paths in (("+", add), ("~", change), ("-", gone)):
        for p in paths:
            print(f"      {sign} {p}")
    if skips:
        print(f"  {len(skips)} records skipped:")
        for s in skips:
            print(f"      ! {s}")
    issues = sources(records, readings)
    if issues:
        print(f"  {len(issues)} sources the registry does not hold:")
        for title, _ in issues:
            print(f"      ? {title}")

    if a.check and (add or change or gone):
        print("  observations/ is behind Airtable. Run with --write.", file=sys.stderr)
        return 1
    if a.write:
        print("  written. Airtable is unchanged: this copy only reads it.")
    if a.file_sources:
        file_sources(issues)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
