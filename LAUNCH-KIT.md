# HatchGrants — Launch Kit (your ~15 min, the validation gate)

Live tracker: **https://nicholastavares55.github.io/hatchgrants/**
Gate: **25+ "alert me" signups from one good post** → I build the paid engine live (it's already built + tested, just needs your go + email credentials).

**The golden rule:** lead with the *free tracker* as a genuinely helpful resource. The alert signup is secondary. Post from a real account, reply to every comment — that's where the trust and signups come from. Pick ONE community, engage for a day, then do the next. Small-business owners are a much bigger, warmer pool than the film world, so there are far more rooms to post in.

> Why this is a different audience from ReelGrants: filmmakers vs. small-business owners. If a post does well here and flat there (or vice-versa), that tells us which Scout to lean Perch into. Both share the same engine — only the data file and the room change.

---

## Option A — Reddit (best first move, real signal fast)
Strong subs: **r/smallbusiness**, **r/Entrepreneur**, **r/EntrepreneurRideAlong**, **r/sweatystartup**, **r/womensbusiness**, **r/veterans** (biz threads), **r/Etsy / r/EtsySellers** (makers).
> ⚠️ Check each sub's rules first — many restrict self-promo to a weekly thread or require you to be an active member. If so, use that thread.

**Title:** I kept missing small-business grant deadlines, so I built a free tracker that keeps the open ones in one place

**Body:**
Every few months there's a "50 small business grants" listicle going around, but half of them closed last year and I'd always find out about the perfect one *after* the deadline. So I put together a free, always-updating tracker of real small-business grants and contests (Amber Grant, Hello Alice, FedEx, Comcast RISE, Verizon Digital Ready, SBIR, Cartier, veteran and maker funds — 30+ and counting). Filter by your type (women-/minority-/veteran-owned, startup, restaurant/retail, maker) and see what's actually open right now vs. when the closed ones typically reopen.

Free to use: https://nicholastavares55.github.io/hatchgrants/

I'm also testing an optional "alert me about grants I qualify for + nudge me before the deadline" feature — there's a signup if that's useful, but the tracker stays free and current either way. Would love to know which grants I'm missing — drop them and I'll add them.

---

## Option B — Facebook small-business groups
(e.g. "Small Business Owners", "Women Entrepreneurs", "Veteran Owned Businesses", "Etsy Sellers", regional "[Your City] Small Business" groups)

Short, conversational version:
> Made a free thing that might help here — a running tracker of small-business grants that shows which are actually open *right now* (and when the closed ones reopen), filterable by business type: https://nicholastavares55.github.io/hatchgrants/ . Trying to make it so nobody misses free money on a deadline again. Tell me which grants I'm missing and I'll add them.

---

## Option C — comment on existing "small business grants" posts/articles
On a Shopify / NerdWallet / "best small business grants 2026" thread:
> If it helps anyone — I keep a free tracker of which of these are actually open right now (and typical reopen windows), filterable by business type: https://nicholastavares55.github.io/hatchgrants/ . Open to additions.

---

## A few rotating one-liners (so you're not pasting the same text)
- "Spent a weekend turning every 'small business grants' listicle into one tracker that only shows what's open. Free, no signup needed: [link]"
- "If you're a [women/veteran/minority]-owned business, there's more free grant money open right now than people realize — put the open ones in one place here: [link]"
- "Built a free grant tracker for small businesses because I was tired of bookmarking grants and forgetting the deadline. Filter by your type: [link]"

---

## What to watch
Signups land in the shared Supabase `signups` table tagged `source=hatchgrants`. Run `python3 engine/signups.py` for the live count (it filters to just HatchGrants). When you hit ~25 from one engaged post, tell me — I flip the engine live. Under ~10 after a fair, well-engaged post → that's a real signal too, and we weigh HatchGrants vs. ReelGrants for where Perch goes next. Either way, nothing's wasted — same engine.
