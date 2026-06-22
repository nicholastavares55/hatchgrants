# 🌱 HatchGrants — Perch Scout #2

**Free money for your business, before the deadline.** HatchGrants tracks real U.S. small-business grants, contests, and funds, then alerts owners about the ones they actually qualify for before they close.

Live: **https://nicholastavares55.github.io/hatchgrants/**

This is the **second product stamped from Perch's reusable engine ("the Flock")** — same matcher / sourcer-verifier / alerter / orchestrator as [ReelGrants](../reelgrants/), pointed at a different niche by swapping the data file. It exists to test whether the framework generalizes *beyond* film grants. See the selection rationale in `../../vault/06-research/scout-02-gauntlet-2026-06-21.md`.

## What's here
| Path | What |
|---|---|
| `index.html` | The landing page + live "Ledger" tracker (warm main-street theme; reads from `grants.json` at runtime) |
| `grants.json` | The fund database — 32 real, verifiable small-business grants (29 shown, 3 unverified hidden) |
| `sources.json` | Per-fund watch registry (the Sourcer's beat; cadence per fund) |
| `engine/match.py` | The paid core: business profile → grants they qualify for, ranked by urgency |
| `engine/refresh.py` | Sourcer/Verifier: re-checks funder pages, auto-closes stale "open", queues the uncertain |
| `engine/alert.py` | Alerter: "just opened" + 14/3/1-day deadline nudges, de-duped via sent-log |
| `engine/run.py` | Orchestrator: runs the whole crew; DRY-RUN by default, live gated on creds |
| `engine/signups.py` | Live signup dashboard (filtered to `source=hatchgrants`) |
| `engine/test_all.py` | Full regression suite — **7/7 green** |
| `LAUNCH-KIT.md` | Ready-to-paste community posts (the validation gate) |

## Run it
```bash
cd engine
python3 test_all.py     # full suite (7/7)
python3 match.py        # demo: match sample founders to grants
python3 run.py          # DRY-RUN full Flock cycle (sends nothing, changes nothing)
python3 signups.py      # live signup count vs the 25 gate (needs .env)
```

## Infra notes
- **Shared detached Supabase project** with ReelGrants (Perch's `nicholastavares55@gmail.com` account). HatchGrants signups land in the same `signups` table tagged `source=hatchgrants`, so no new table/SQL was needed — capture works immediately. The dashboard and the live Orchestrator both filter to that tag, keeping the two products cleanly separate.
- **`engine/.env`** holds the Supabase service key — gitignored, never committed. The anon key in `index.html` is INSERT-only by design.
- **Deploy:** GitHub Pages from `github.com/nicholastavares55/hatchgrants`.

## The gate
25+ "alert me" signups from one genuine community post → flip the engine live (needs `RESEND_API_KEY` + a verified sender, both gated on Nick). Until then the engine stays in dry-run. Validate before scaling — building more Scouts before this one earns a signal is the trap we're avoiding.
