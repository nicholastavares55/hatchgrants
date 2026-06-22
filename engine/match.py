#!/usr/bin/env python3
"""
HatchGrants — matching engine core (offline, no accounts needed).

The heart of the PAID product: given a small-business owner's profile, it reads the
tracked grants, figures out which ones they actually qualify for, sorts by urgency,
and produces the exact "alert" text a member would receive.

It runs entirely offline against grants.json. The production engine wraps this with
(a) a daily source-poller that refreshes grants.json and (b) an email/SMS dispatcher.
Both need accounts; THIS does not, and it's the part worth proving first because it's
what people pay for. (Same proven core as ReelGrants — different data file. That reuse
is the whole point of Perch's "the Flock" engine.)

Usage:
    python3 match.py                 # demo: runs 3 sample founder profiles
    python3 match.py --test          # run the built-in assertions
"""
import json, sys, datetime, re
from pathlib import Path

GRANTS_PATH = Path(__file__).resolve().parent.parent / "grants.json"
TODAY = datetime.date(2026, 6, 21)  # pinned for reproducible demo/tests

# --- type synonyms so an owner's self-described business maps to grant categories ---
TYPE_MAP = {
    "women-owned": "Women-Owned", "women": "Women-Owned", "woman": "Women-Owned",
    "female": "Women-Owned",
    "minority-owned": "Minority-Owned", "minority": "Minority-Owned",
    "bipoc": "Minority-Owned", "black": "Minority-Owned", "latino": "Minority-Owned",
    "veteran-owned": "Veteran-Owned", "veteran": "Veteran-Owned", "military": "Veteran-Owned",
    "startup/tech": "Startup/Tech", "startup": "Startup/Tech", "tech": "Startup/Tech",
    "restaurant/retail": "Restaurant/Retail", "restaurant": "Restaurant/Retail",
    "retail": "Restaurant/Retail", "food": "Restaurant/Retail", "brick-and-mortar": "Restaurant/Retail",
    "maker/creative": "Maker/Creative", "maker": "Maker/Creative",
    "creative": "Maker/Creative", "artisan": "Maker/Creative", "craft": "Maker/Creative",
    "general": "General",
}
# Categories open to essentially every small business (surfaced for everyone).
BROAD_CATEGORIES = {"General"}


def load_grants():
    data = json.loads(GRANTS_PATH.read_text())
    return data["grants"]


def parse_deadline(deadline: str):
    """Return (date_or_None, is_hard_date). Accepts '2026-07-06', '2026-07-06 (final)' etc."""
    if not deadline:
        return None, False
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", deadline)
    if m:
        y, mo, d = map(int, m.groups())
        try:
            return datetime.date(y, mo, d), True
        except ValueError:
            return None, False
    return None, False


def days_left(grant):
    dt, hard = parse_deadline(grant.get("deadline", ""))
    if dt and hard:
        return (dt - TODAY).days
    return None


def match_for(profile, grants):
    """profile = {types:[...], want_open_only:bool}
    Returns matched grants sorted by urgency, each annotated with reasons + days_left.
    Every owner sees grants for their identity/type PLUS the broad 'General' funds."""
    wanted = set()
    for d in profile.get("types", []):
        key = d.strip().lower()
        wanted.add(TYPE_MAP.get(key, d.strip()))

    results = []
    for g in grants:
        if g.get("status") == "verify":
            continue  # never surface unverified rows
        cat = g.get("category", "")
        reasons = []
        cat_hit = cat in wanted
        broad_hit = cat in BROAD_CATEGORIES
        if not (cat_hit or broad_hit):
            continue
        if cat_hit:
            reasons.append(f"fits your business ({cat})")
        elif broad_hit:
            reasons.append("open to any small business")

        dl = days_left(g)
        status = g.get("status")
        if dl is not None and dl >= 0:
            reasons.append(f"closes in {dl} days")
        elif status == "open":
            reasons.append("open now")
        elif status == "rolling":
            reasons.append("rolling — apply anytime")
        elif status == "soon" or (status or "").startswith("opening"):
            reasons.append("opening soon")
        else:
            reasons.append(f"typical window: {g.get('deadline','annual')}")

        # urgency score: lower = more urgent (surfaced first)
        if dl is not None and dl >= 0:
            score = dl
        elif status == "open":
            score = 5
        elif status == "rolling":
            score = 30          # genuinely always-open (monthly/continuous)
        elif status == "soon" or (status or "").startswith("opening"):
            score = 40
        else:
            score = 365         # closed-recurring / annual window

        if profile.get("want_open_only") and score > 60:
            continue

        results.append({**g, "_score": score, "_days_left": dl, "_reasons": reasons})

    results.sort(key=lambda x: (x["_score"], x["name"]))
    return results


def alert_text(profile_name, matched, limit=5):
    if not matched:
        return f"Hi {profile_name} — no matching grants are open right now. We'll email you the moment one is."
    lines = [f"Hi {profile_name} — {len(matched)} grants match your business. Top picks:\n"]
    for g in matched[:limit]:
        lines.append(f"• {g['name']} ({g['funder']}) — {g['award_amount']}\n  {'; '.join(g['_reasons'])}\n  {g['url']}")
    return "\n".join(lines)


DEMO_PROFILES = [
    {"name": "Dana (woman-owned bakery)", "types": ["women-owned"], "want_open_only": False},
    {"name": "Marcus (veteran-owned logistics)", "types": ["veteran"], "want_open_only": False},
    {"name": "Priya (fintech startup)", "types": ["startup/tech"], "want_open_only": True},
]


def run_demo():
    grants = load_grants()
    for p in DEMO_PROFILES:
        matched = match_for(p, grants)
        print("=" * 70)
        print(alert_text(p["name"], matched))
        print()


def run_tests():
    grants = load_grants()
    # 1) deadline parsing
    assert parse_deadline("2026-07-06") == (datetime.date(2026, 7, 6), True)
    assert parse_deadline("rolling (monthly)")[0] is None
    # 2) a woman-owned founder sees Women-Owned + broad General funds, not veteran-only rows
    women = match_for({"types": ["women-owned"]}, grants)
    names = {g["name"] for g in women}
    assert "Amber Grant for Women" in names, "woman-owned should see the Amber Grant"
    assert "Galaxy Grant" in names, "everyone should see broad 'General' funds"
    assert "Warrior Rising VetBiz" not in names, "woman-owned should NOT get a veteran-only grant"
    # 3) a general (no type) founder gets General funds but not identity-locked ones
    gen = {g["name"] for g in match_for({"types": []}, grants)}
    assert "Galaxy Grant" in gen and "Amber Grant for Women" not in gen, "general user should see only broad funds"
    # 4) urgency ordering: rolling/open outranks a closed-recurring annual row
    assert women[0]["_score"] <= women[-1]["_score"]
    # 5) unverified rows never surface (Red Backpack Fund is status 'verify')
    everyone = {g["name"] for g in match_for(
        {"types": ["women-owned", "veteran", "startup/tech", "minority", "restaurant", "maker"]}, grants)}
    assert "The Red Backpack Fund" not in everyone, "verify-status row should be hidden"
    print("All tests passed ✓")


if __name__ == "__main__":
    if "--test" in sys.argv:
        run_tests()
    else:
        run_demo()
