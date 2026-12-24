#!/usr/bin/env python3
"""State tool for Bucket 8 (Viral IG Story Breakdown).

Keeps the living seed list of Instagram accounts, the no-repeat log of Reels
already given to the creator, and the 6-hour smart pre-scan cache. Every write
is atomic (temp file + os.replace) and guarded by an fcntl.flock lock, just
like buckets/anthology/pick_episode.py.

Usage:
  python3 manage_reels.py status
  python3 manage_reels.py list-seeds
  python3 manage_reels.py add-seed <handle>
  python3 manage_reels.py is-used <url_or_shortcode>
  python3 manage_reels.py record --url <url> --handle <handle> --views <int> --published-utc <iso>
                                 [--title <str>] [--fallback <str>]
  python3 manage_reels.py cache-set (--file <json_path> | --stdin) [--cutoff-utc <iso>] [--ttl-hours 6]
  python3 manage_reels.py cache-next [--ttl-hours 6]
  python3 manage_reels.py cache-clear
  python3 manage_reels.py reset --yes

Every subcommand prints JSON to stdout (status prints a short plain summary,
or JSON with --json). Exit code 0 on success, 2 on bad input.
"""
import argparse
import contextlib
import datetime as dt
import fcntl
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
SEED_FILE = HERE / "seed_accounts.json"
USED_FILE = HERE / "used_reels.json"
QUEUE_FILE = HERE / "queue.json"
LOCK_FILE = HERE / ".reels.lock"

DEFAULT_TTL_HOURS = 6
EMPTY_QUEUE = {"scanned_at_utc": None, "ttl_hours": DEFAULT_TTL_HOURS, "cutoff_utc": None, "items": []}

# Instagram shortcodes: letters, digits, "_" and "-".
SHORTCODE = r"[A-Za-z0-9_-]+"
PATH_CODE = re.compile(r"/(?:reels?|p|tv)/(" + SHORTCODE + r")(?:/|$)")
RAW_CODE = re.compile(r"^" + SHORTCODE + r"$")
HANDLE_OK = re.compile(r"^[a-z0-9._]{1,30}$")


class InputError(Exception):
    pass


# ---------------------------------------------------------------- helpers

def now_utc() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def iso(t: dt.datetime) -> str:
    return t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(value):
    """Parse an ISO-8601 timestamp (Z, offset, or naive = UTC). Returns None if empty/invalid."""
    if not value or not isinstance(value, str):
        return None
    text = value.strip()
    if text.endswith(("Z", "z")):
        text = text[:-1] + "+00:00"
    try:
        parsed = dt.datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    return parsed.astimezone(dt.timezone.utc)


def load_json(path: Path, default):
    if not path.exists():
        return default
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return default
    return json.loads(text)


def save_json_atomic(path: Path, data) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


@contextlib.contextmanager
def locked():
    with open(LOCK_FILE, "a", encoding="utf-8") as lock_fh:
        fcntl.flock(lock_fh.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(lock_fh.fileno(), fcntl.LOCK_UN)


def emit(data) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False))


def extract_shortcode(value: str) -> str:
    """Return the Instagram Reel shortcode from a full URL or a raw shortcode."""
    if value is None:
        raise InputError("missing URL or shortcode")
    text = value.strip()
    if not text:
        raise InputError("empty URL or shortcode")
    if "instagram.com" in text.lower() or text.startswith("/"):
        candidate = text if "://" in text or text.startswith("/") else "https://" + text
        path = urlparse(candidate).path
        m = PATH_CODE.search(path)
        if not m:
            raise InputError(f"no Reel shortcode found in URL: {value}")
        return m.group(1)
    text = text.split("?", 1)[0].split("#", 1)[0].strip("/")
    if RAW_CODE.match(text):
        return text
    raise InputError(f"not a valid Instagram URL or shortcode: {value}")


def normalize_handle(value: str) -> str:
    text = (value or "").strip()
    if "instagram.com" in text.lower():
        candidate = text if "://" in text else "https://" + text
        parts = [p for p in urlparse(candidate).path.split("/") if p]
        text = parts[0] if parts else ""
    text = text.lstrip("@").strip().strip("/").lower()
    if not HANDLE_OK.match(text):
        raise InputError(f"not a valid Instagram handle: {value}")
    return text


def reel_url(shortcode: str) -> str:
    return f"https://www.instagram.com/reel/{shortcode}/"


def parse_views(value) -> int:
    """Accept ints or strings like '1.2M', '337K', '1,234,567'."""
    if isinstance(value, bool):
        raise InputError("views must be a number")
    if isinstance(value, (int, float)):
        return int(value)
    text = str(value or "").strip().replace(",", "").replace(" ", "").upper()
    m = re.fullmatch(r"(\d+(?:\.\d+)?)([KMB]?)", text)
    if not m:
        raise InputError(f"invalid views value: {value!r}")
    mult = {"": 1, "K": 1_000, "M": 1_000_000, "B": 1_000_000_000}[m.group(2)]
    return int(round(float(m.group(1)) * mult))


# ---------------------------------------------------------------- state loaders

def load_seeds() -> dict:
    data = load_json(SEED_FILE, {"accounts": []})
    if isinstance(data, list):
        data = {"accounts": data}
    data.setdefault("accounts", [])
    return data


def load_used() -> dict:
    data = load_json(USED_FILE, {"used": []})
    if isinstance(data, list):
        data = {"used": data}
    data.setdefault("used", [])
    return data


def load_queue() -> dict:
    data = load_json(QUEUE_FILE, dict(EMPTY_QUEUE))
    if isinstance(data, list):
        data = dict(EMPTY_QUEUE, items=data)
    for key, value in EMPTY_QUEUE.items():
        data.setdefault(key, value if not isinstance(value, list) else [])
    return data


def used_shortcodes(used: dict) -> set:
    return {u.get("shortcode") for u in used["used"] if u.get("shortcode")}


def item_shortcode(item: dict) -> str:
    if item.get("shortcode"):
        return extract_shortcode(str(item["shortcode"]))
    for key in ("url", "reel_url", "link"):
        if item.get(key):
            return extract_shortcode(str(item[key]))
    raise InputError(f"queue item has no shortcode or url: {item!r}")


def normalize_item(item: dict) -> dict:
    if not isinstance(item, dict):
        raise InputError(f"queue item must be an object: {item!r}")
    code = item_shortcode(item)
    out = dict(item)
    out["shortcode"] = code
    out["url"] = reel_url(code)
    if out.get("handle"):
        out["handle"] = normalize_handle(str(out["handle"]))
    out["views"] = parse_views(out.get("views", 0))
    return out


def queue_state(queue: dict, ttl_hours: float, used: set):
    """Return (fresh: bool, age_hours or None, unused_items sorted by views desc)."""
    scanned = parse_iso(queue.get("scanned_at_utc"))
    items = []
    for raw in queue.get("items", []):
        try:
            item = normalize_item(raw)
        except InputError:
            continue
        if item["shortcode"] not in used:
            items.append(item)
    items.sort(key=lambda i: i["views"], reverse=True)
    if scanned is None:
        return False, None, items
    age = (now_utc() - scanned).total_seconds() / 3600.0
    return age <= ttl_hours, age, items


# ---------------------------------------------------------------- commands

def cmd_status(args) -> int:
    with locked():
        seeds = load_seeds()
        used = load_used()
        queue = load_queue()
        ttl = args.ttl_hours if args.ttl_hours is not None else float(queue.get("ttl_hours") or DEFAULT_TTL_HOURS)
        fresh, age, unused = queue_state(queue, ttl, used_shortcodes(used))
    summary = {
        "seed_accounts": len(seeds["accounts"]),
        "used_reels": len(used["used"]),
        "cache_scanned_at_utc": queue.get("scanned_at_utc"),
        "cache_age_hours": None if age is None else round(age, 2),
        "cache_ttl_hours": ttl,
        "cache_fresh": fresh,
        "cache_items": len(queue.get("items", [])),
        "cache_unused_items": len(unused),
        "cache_next_would_hit": bool(fresh and unused),
    }
    if args.json:
        emit(summary)
    else:
        age_txt = "never scanned" if age is None else f"{age:.2f}h old"
        print(f"seeds {summary['seed_accounts']} | used {summary['used_reels']} | "
              f"cache {age_txt}, {'fresh' if fresh else 'stale'} (ttl {ttl:g}h) | "
              f"queue unused {len(unused)} / {summary['cache_items']}")
    return 0


def cmd_list_seeds(args) -> int:
    with locked():
        seeds = load_seeds()
    emit(seeds["accounts"])
    return 0


def cmd_add_seed(args) -> int:
    handle = normalize_handle(args.handle)
    with locked():
        seeds = load_seeds()
        existing = {normalize_handle(a["handle"]) for a in seeds["accounts"] if a.get("handle")}
        if handle in existing:
            emit({"handle": handle, "added": False, "reason": "already present", "seed_count": len(seeds["accounts"])})
            return 0
        entry = {
            "handle": handle,
            "reels_url": f"https://www.instagram.com/{handle}/reels/",
            "added_at": iso(now_utc()),
            "source": args.source,
        }
        seeds["accounts"].append(entry)
        save_json_atomic(SEED_FILE, seeds)
    emit({"handle": handle, "added": True, "account": entry, "seed_count": len(seeds["accounts"])})
    return 0


def cmd_is_used(args) -> int:
    code = extract_shortcode(args.url_or_shortcode)
    with locked():
        used = load_used()
        match = next((u for u in used["used"] if u.get("shortcode") == code), None)
    result = {"shortcode": code, "used": match is not None}
    if match is not None:
        result["record"] = match
    emit(result)
    return 0


def cmd_record(args) -> int:
    code = extract_shortcode(args.url)
    handle = normalize_handle(args.handle)
    views = parse_views(args.views)
    published = parse_iso(args.published_utc)
    if published is None:
        raise InputError(f"invalid --published-utc: {args.published_utc!r} (use ISO-8601, e.g. 2026-12-22T18:05:00Z)")
    with locked():
        used = load_used()
        existing = next((u for u in used["used"] if u.get("shortcode") == code), None)
        if existing is None:
            entry = {
                "shortcode": code,
                "url": reel_url(code),
                "handle": handle,
                "views": views,
                "published_utc": iso(published),
            }
            if args.title:
                entry["title"] = args.title
            if args.fallback:
                entry["fallback"] = args.fallback
            entry["recorded_at"] = iso(now_utc())
            used["used"].append(entry)
            save_json_atomic(USED_FILE, used)
        queue = load_queue()
        before = len(queue["items"])
        kept = []
        for raw in queue["items"]:
            try:
                if item_shortcode(raw) == code:
                    continue
            except InputError:
                pass
            kept.append(raw)
        removed = before - len(kept)
        if removed:
            queue["items"] = kept
            save_json_atomic(QUEUE_FILE, queue)
    emit({
        "shortcode": code,
        "recorded": existing is None,
        "already_recorded": existing is not None,
        "record": existing if existing is not None else entry,
        "removed_from_queue": removed,
        "used_count": len(used["used"]),
    })
    return 0


def cmd_cache_set(args) -> int:
    if args.stdin:
        text = sys.stdin.read()
    else:
        path = Path(args.file)
        if not path.is_file():
            raise InputError(f"file not found: {args.file}")
        text = path.read_text(encoding="utf-8")
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise InputError(f"invalid JSON input: {exc}")
    cutoff = None
    if isinstance(data, dict):
        items = data.get("items", data.get("reels", []))
        cutoff = data.get("cutoff_utc")
    elif isinstance(data, list):
        items = data
    else:
        raise InputError("input must be a JSON list of Reels or an object with an 'items' list")
    if not isinstance(items, list):
        raise InputError("'items' must be a list")
    if args.cutoff_utc:
        cutoff = args.cutoff_utc
    if cutoff is not None and parse_iso(cutoff) is None:
        raise InputError(f"invalid cutoff_utc: {cutoff!r}")

    with locked():
        used = used_shortcodes(load_used())
        best = {}
        skipped_used = 0
        for raw in items:
            item = normalize_item(raw)
            if item["shortcode"] in used:
                skipped_used += 1
                continue
            prev = best.get(item["shortcode"])
            if prev is None or item["views"] > prev["views"]:
                best[item["shortcode"]] = item
        ranked = sorted(best.values(), key=lambda i: i["views"], reverse=True)
        queue = {
            "scanned_at_utc": iso(now_utc()),
            "ttl_hours": args.ttl_hours if args.ttl_hours is not None else DEFAULT_TTL_HOURS,
            "cutoff_utc": iso(parse_iso(cutoff)) if cutoff else None,
            "items": ranked,
        }
        save_json_atomic(QUEUE_FILE, queue)
    emit({
        "stored": len(ranked),
        "skipped_used": skipped_used,
        "scanned_at_utc": queue["scanned_at_utc"],
        "ttl_hours": queue["ttl_hours"],
        "cutoff_utc": queue["cutoff_utc"],
        "top": ranked[0] if ranked else None,
    })
    return 0


def cmd_cache_next(args) -> int:
    with locked():
        queue = load_queue()
        used = used_shortcodes(load_used())
        ttl = args.ttl_hours if args.ttl_hours is not None else float(queue.get("ttl_hours") or DEFAULT_TTL_HOURS)
        fresh, age, unused = queue_state(queue, ttl, used)
    base = {
        "scanned_at_utc": queue.get("scanned_at_utc"),
        "age_hours": None if age is None else round(age, 2),
        "ttl_hours": ttl,
        "cutoff_utc": queue.get("cutoff_utc"),
    }
    if not fresh:
        emit(dict({"hit": False, "reason": "stale"}, **base))
        return 0
    if not unused:
        emit(dict({"hit": False, "reason": "empty"}, **base))
        return 0
    emit(dict({"hit": True, "item": unused[0], "remaining_unused": len(unused) - 1}, **base))
    return 0


def cmd_cache_clear(args) -> int:
    with locked():
        save_json_atomic(QUEUE_FILE, dict(EMPTY_QUEUE))
    emit({"cleared": "queue", "queue": EMPTY_QUEUE})
    return 0


def cmd_reset(args) -> int:
    if not args.yes:
        print("Pass --yes to clear used_reels.json and queue.json", file=sys.stderr)
        return 2
    with locked():
        save_json_atomic(USED_FILE, {"used": []})
        save_json_atomic(QUEUE_FILE, dict(EMPTY_QUEUE))
    emit({"reset": True, "used_reels": 0, "queue_items": 0, "seed_accounts_kept": len(load_seeds()["accounts"])})
    return 0


# ---------------------------------------------------------------- CLI

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Bucket 8 Viral IG Story Breakdown state tool")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("status", help="show seed, used and cache counts")
    p.add_argument("--json", action="store_true", help="print JSON instead of a one-line summary")
    p.add_argument("--ttl-hours", type=float, default=None, help="override the cache TTL for the freshness check")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("list-seeds", help="print the seed accounts as JSON")
    p.set_defaults(func=cmd_list_seeds)

    p = sub.add_parser("add-seed", help="add an Instagram account to the seed list")
    p.add_argument("handle", help="@handle, handle, or profile URL")
    p.add_argument("--source", default="discovered", help="value for the 'source' field (default: discovered)")
    p.set_defaults(func=cmd_add_seed)

    p = sub.add_parser("is-used", help="check whether a Reel was already given")
    p.add_argument("url_or_shortcode")
    p.set_defaults(func=cmd_is_used)

    p = sub.add_parser("record", help="log a delivered Reel so it is never repeated")
    p.add_argument("--url", required=True, help="Reel URL or shortcode")
    p.add_argument("--handle", required=True)
    p.add_argument("--views", required=True)
    p.add_argument("--published-utc", required=True, help="ISO-8601 publish time from the Reel's <time datetime>")
    p.add_argument("--title", default=None)
    p.add_argument("--fallback", default=None, help="fallback used, e.g. '72h/300K' or '48h/150K' or 'search'")
    p.set_defaults(func=cmd_record)

    p = sub.add_parser("cache-set", help="store a freshly scanned ranked list of qualifying Reels")
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--file", help="JSON file: a list of Reels or {\"cutoff_utc\": ..., \"items\": [...]}")
    src.add_argument("--stdin", action="store_true", help="read the same JSON from stdin")
    p.add_argument("--cutoff-utc", default=None, help="the 48h cutoff used for this scan (ISO-8601)")
    p.add_argument("--ttl-hours", type=float, default=None, help="cache lifetime in hours (default: 6)")
    p.set_defaults(func=cmd_cache_set)

    p = sub.add_parser("cache-next", help="return the top unused cached Reel if the cache is fresh")
    p.add_argument("--ttl-hours", type=float, default=None, help="cache lifetime in hours (default: the queue's ttl_hours, 6)")
    p.set_defaults(func=cmd_cache_next)

    p = sub.add_parser("cache-clear", help="clear queue.json")
    p.set_defaults(func=cmd_cache_clear)

    p = sub.add_parser("reset", help="clear used_reels.json and queue.json (seed list is kept)")
    p.add_argument("--yes", action="store_true", help="confirm reset")
    p.set_defaults(func=cmd_reset)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        return args.func(args)
    except InputError as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
