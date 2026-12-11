"""Deterministic, offline publication ledger checks. No network access."""
import argparse
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlsplit

MAX_BYTES = 1_000_000

def pairs(items):
    out = {}
    for key, value in items:
        if key in out:
            raise ValueError("duplicate JSON key: " + key)
        out[key] = value
    return out

def parse_time(value):
    if not isinstance(value, str):
        raise ValueError("timestamp must be a string")
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("timezone required")
    return dt.astimezone(timezone.utc)

def string(value):
    return isinstance(value, str) and bool(value.strip())

def url_ok(value):
    if not string(value):
        return False
    try:
        u = urlsplit(value)
        return bool(u.scheme == "https" and u.hostname and not u.username and not u.password
                    and not any(c.isspace() for c in value))
    except ValueError:
        return False

def evaluate(data, now):
    findings = []
    def add(code, path, severity="BLOCK"):
        findings.append({"severity": severity, "code": code, "path": path})
    def result():
        status = "BLOCK" if any(f["severity"] == "BLOCK" for f in findings) else "REVIEW" if findings else "PASS"
        return {"status": status, "scope": "structural_preflight_only", "findings": findings}
    if not isinstance(data, dict):
        add("invalid_ledger", "$")
        return result()
    def timestamp(value, path):
        try:
            dt = parse_time(value)
            if dt > now:
                add("future_timestamp", path)
            return dt
        except (ValueError, TypeError, OverflowError):
            add("invalid_timestamp", path)
            return None
    for name in ("title", "audience", "reader_value"):
        if not string(data.get(name)):
            add("required_text", name)
    kind = data.get("kind")
    if kind not in ("news", "guide", "analysis", "creator"):
        add("invalid_kind", "kind")
    if type(data.get("headline")) is not bool:
        add("invalid_headline_flag", "headline")
    published = timestamp(data.get("published_at"), "published_at")
    if "prior_published_at" in data:
        prior = timestamp(data["prior_published_at"], "prior_published_at")
        if prior is not None and published is not None and prior != published:
            add("publication_date_changed", "published_at")
    if "updated_at" in data:
        updated = timestamp(data["updated_at"], "updated_at")
        if updated is not None and published is not None and updated < published:
            add("revision_before_publication", "updated_at")
    if data.get("headline") is True and published is not None and now - published > timedelta(hours=24):
        add("stale_headline", "published_at")
    sources = data.get("sources")
    source_ids = set()
    if not isinstance(sources, list) or not sources:
        add("missing_sources", "sources")
        sources = []
    for i, source in enumerate(sources):
        path = f"sources[{i}]"
        if not isinstance(source, dict):
            add("invalid_source", path)
            continue
        sid = source.get("id")
        if not string(sid) or sid in source_ids:
            add("missing_or_duplicate_source_id", path + ".id")
        else:
            source_ids.add(sid)
        if not url_ok(source.get("url")):
            add("invalid_source_url", path + ".url")
        checked = timestamp(source.get("checked_at"), path + ".checked_at")
        if checked is not None and kind == "news" and now - checked > timedelta(hours=24):
            add("source_check_stale", path + ".checked_at", "REVIEW")
        if "published_at" in source:
            source_published = timestamp(source["published_at"], path + ".published_at")
            if checked is not None and source_published is not None and checked < source_published:
                add("source_check_before_publication", path + ".checked_at", "REVIEW")
    claims = data.get("claims")
    if not isinstance(claims, list) or not claims:
        add("missing_claims", "claims")
        claims = []
    for i, claim in enumerate(claims):
        path = f"claims[{i}]"
        if not isinstance(claim, dict):
            add("invalid_claim", path)
            continue
        if not string(claim.get("text")):
            add("required_text", path + ".text")
        ids = claim.get("source_ids")
        if not isinstance(ids, list) or not ids or not all(string(x) and x in source_ids for x in ids):
            add("unlinked_claim", path + ".source_ids")
        if not string(claim.get("evidence")):
            add("missing_evidence_note", path + ".evidence")
        state = claim.get("state")
        if state == "uncertain":
            add("uncertain_claim", path + ".state", "REVIEW")
        elif state != "confirmed":
            add("unconfirmed_claim", path + ".state")
    cover = data.get("cover")
    if not isinstance(cover, dict):
        add("missing_cover_decision", "cover")
    else:
        rights = cover.get("rights")
        if rights not in ("owned", "licensed", "public-domain", "omitted"):
            add("unresolved_cover_rights", "cover.rights")
        if not string(cover.get("evidence")):
            add("missing_cover_evidence", "cover.evidence")
        if rights != "omitted" and not string(cover.get("alt")):
            add("missing_alt_text", "cover.alt", "REVIEW")
    return result()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("ledger", type=Path)
    ap.add_argument("--as-of", required=True, help="ISO-8601 timestamp including timezone")
    a = ap.parse_args()
    try:
        with a.ledger.open("rb") as f:
            raw = f.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("ledger exceeds byte limit")
        data = json.loads(raw.decode("utf-8"), object_pairs_hook=pairs,
                          parse_constant=lambda s: (_ for _ in ()).throw(ValueError("invalid JSON constant")))
        report = evaluate(data, parse_time(a.as_of))
    except (OSError, UnicodeError, ValueError, TypeError, OverflowError, RecursionError) as e:
        report = {"status": "BLOCK", "scope": "structural_preflight_only",
                  "findings": [{"severity": "BLOCK", "code": "invalid_input", "path": "$", "detail": str(e)}]}
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return {"PASS": 0, "REVIEW": 1, "BLOCK": 2}[report["status"]]

if __name__ == "__main__":
    raise SystemExit(main())
