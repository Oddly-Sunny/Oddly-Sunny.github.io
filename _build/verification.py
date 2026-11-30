#!/usr/bin/env python3
"""Builds oddlysunny.com/verification/ from each brand site's public /verification.json.

Run from repo root before each push:  python3 _build/verification.py
  - fetches https://<host>/verification.json for every brand in BRAND_HOSTS
  - writes _build/verification_snapshot.json (normalized, committed) and verification/index.html
  python3 _build/verification.py --offline   re-renders from the committed snapshot (no network)
build.py also re-renders the page from the snapshot, so a full build never drops it.

Only brands whose site serves a JSON file with a sources list are included. Nothing is invented:
counts come from sources[].monitor, changes from changes[]. Wording rule: "manual" and "blind"
sources are "checked by hand"; only "weekly" sources are called monitored weekly.
"""
import os, sys, json, datetime, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build as B

SNAPSHOT = os.path.join(HERE, "verification_snapshot.json")
# product slug in build.PRODUCTS -> public host that may serve /verification.json
BRAND_HOSTS = [("dmv-iq", "dmv-iq.com"), ("drive-iq-canada", "driveiqcanada.com"), ("aviator-iq", "aviator-iq.com"),
               ("insurance-pass", "insurance-pass.com"), ("citizen-pass", "citizen-pass.com"),
               ("mariner-iq", "mariner-iq.com"), ("airwaves-iq", "airwaves-iq.com")]
KIND = {"correction": "Correction", "source-update": "Source update", "added": "Added", "retired": "Retired"}
MONITORS = ("weekly", "manual", "blind")
LAST_N = 10


def fetch(host):
    """Returns (data, None) or (None, reason). A site that answers with HTML (for example a 404 page) is not a source."""
    url = f"https://{host}/verification.json"
    req = urllib.request.Request(url, headers={"User-Agent": "oddlysunny-build/1.0", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            ctype = r.headers.get("Content-Type", "")
            body = r.read()
    except Exception as e:  # HTTPError (404 etc.), timeouts
        return None, f"not served ({getattr(e, 'code', type(e).__name__)})"
    if "json" not in ctype:
        return None, f"not served (answers {ctype.split(';')[0] or 'no content type'}, not JSON)"
    try:
        data = json.loads(body)
    except ValueError:
        return None, "not valid JSON"
    if not isinstance(data.get("sources"), list):
        return None, "JSON has no sources list"
    return data, None


def source_title(c, by_id, by_slot):
    """Resolves a change to a source title across the schema variants:
    DMV IQ / Aviator IQ: change.source is a sources[].id.
    Drive IQ CA: change.source is often a slot group (for example "MB-commercial"); sourceIds[] holds the ids.
    Aviator IQ: pool-wide changes have source null and an exams[] list."""
    for sid in [c.get("source")] + list(c.get("sourceIds") or []):
        if sid and sid in by_id: return by_id[sid].get("title") or sid
    if c.get("source") in by_slot: return by_slot[c["source"]].get("title")
    exams = c.get("exams") or []
    if exams: return f"Question pools for {len(exams)} exam{'s' if len(exams) != 1 else ''}"
    return c.get("source") or "Several sources"


def normalize(slug, host, data):
    sources = data["sources"]
    by_id = {s.get("id"): s for s in sources}
    by_slot = {}
    for s in sources:
        if s.get("slot"): by_slot.setdefault(s["slot"], s)
    counts = {m: sum(1 for s in sources if s.get("monitor") == m) for m in MONITORS}
    other = len(sources) - sum(counts.values())
    if other: print(f"  note: {host} has {other} sources with an unknown monitor value; counted in total only")
    changes = []
    for i, c in enumerate(data.get("changes") or []):
        if not c.get("date") or not c.get("summary"): continue
        anchor = f"#{c['id']}" if c.get("id") else ""
        changes.append({"date": c["date"], "order": i, "source": source_title(c, by_id, by_slot),
                        "kind": c.get("kind"), "summary": c["summary"], "questions": c.get("questions"),
                        "href": f"https://{host}/changes/{anchor}"})
    changes.sort(key=lambda x: (x["date"], -x["order"]), reverse=True)
    since = (datetime.date.today() - datetime.timedelta(days=90)).isoformat()
    return {"slug": slug, "name": B.BY[slug]["name"], "host": host, "updatedAt": data.get("updatedAt"),
            "total": len(sources), "counts": counts,
            # every logged change entry, and those dated in the 90 days before the fetch (homepage diagram hover card)
            "changesTotal": len(changes), "changes90": sum(1 for c in changes if c["date"] >= since),
            # questions touched by corrections and new-edition updates (retired questions are not counted)
            "questionsUpdated": sum(c.get("questions") or 0 for c in changes if c.get("kind") in ("correction", "source-update")),
            "lastChange": changes[0]["date"] if changes else None, "changes": changes[:LAST_N]}


def fetch_all():
    brands, excluded = [], []
    for slug, host in BRAND_HOSTS:
        data, why = fetch(host)
        if data is None:
            excluded.append({"name": B.BY[slug]["name"], "host": host, "reason": why})
            print(f"  skip {host}: {why}")
            continue
        n = normalize(slug, host, data)
        print(f"  ok   {host}: {n['total']} sources {n['counts']}, {len(data.get('changes') or [])} changes, updated {n['updatedAt']}")
        brands.append(n)
    return {"fetchedAt": datetime.date.today().isoformat(), "brands": brands, "excluded": excluded}


def fmt_date(d):
    try: return datetime.date.fromisoformat(d[:10]).strftime("%b %-d, %Y")
    except (ValueError, TypeError): return B.esc(str(d or ""))


MORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verification_more.json")
PER_BRAND = 3   # latest-changes list: at most this many entries per brand, so the list shows the whole portfolio


def load_more():
    """Brands without a public /verification.json yet (hand-kept file, see its _about)."""
    if not os.path.exists(MORE_FILE): return []
    with open(MORE_FILE, encoding="utf-8") as f: more = json.load(f)["brands"]
    for m in more:
        m["name"] = B.BY[m["slug"]]["name"]
        for i, c in enumerate(m["changes"]):
            c.setdefault("order", i); c["href"] = f"https://{m['host']}/"; c["site"] = True
    return more


def page_html(snap):
    esc = B.esc
    brands = snap["brands"]
    more = [m for m in load_more() if m["slug"] not in {b["slug"] for b in brands}]
    order = {b["slug"]: i for i, b in enumerate(brands + more)}
    rows = "".join(
        f'<tr id="{b["slug"]}"><th scope="row"><a href="https://{b["host"]}/changes/">{esc(b["name"])}</a><span>{esc(b["host"])}</span></th>'
        f'<td>{b["total"]:,}</td><td>{b["counts"]["weekly"]:,}</td><td>{b["counts"]["manual"]:,}</td><td>{b["counts"]["blind"]:,}</td>'
        f'<td>{fmt_date(b["updatedAt"])}</td></tr>' for b in brands)
    tot = lambda k: sum(b["counts"][k] for b in brands)
    total_row = (f'<tr class="vh-tot"><th scope="row">All brands</th><td>{sum(b["total"] for b in brands):,}</td>'
                 f'<td>{tot("weekly"):,}</td><td>{tot("manual"):,}</td><td>{tot("blind"):,}</td><td></td></tr>') if len(brands) > 1 else ""
    merged = sorted(((c, b) for b in brands + more for c in b["changes"][:PER_BRAND]),
                    key=lambda cb: (cb[0]["date"], -order[cb[1]["slug"]], -cb[0]["order"]), reverse=True)[:LAST_N]
    more_rows = "".join(
        f'<tr id="{m["slug"]}"><th scope="row"><a href="https://{m["host"]}/">{esc(m["name"])}</a><span>{esc(m["host"])}</span></th>'
        f'<td class="vh-tw-txt">{esc(m["tracks"])}</td><td>{fmt_date(m["lastChecked"])}</td>'
        f'<td class="vh-tw-txt">{(fmt_date(m["changes"][0]["date"]) + ": " + esc(m["changes"][0]["summary"])) if m["changes"] else "No change needed"}</td></tr>'
        for m in more)
    more_block = f"""
    <h3 class="vh-h3">More brands</h3>
    <p class="sn-sub">These brands are watched by the same weekly checks. Their own public change logs are not published yet, so here is what each one tracks and its latest update.</p>
    <div class="vh-tw"><table class="vh-table vh-more">
      <thead><tr><th scope="col">Brand</th><th scope="col">What we track</th><th scope="col">Last checked</th><th scope="col">Latest update</th></tr></thead>
      <tbody>{more_rows}</tbody>
    </table></div>""" if more else ""
    def qn(n):
        if n is None: return ""
        return f'<span>{n:,} question{"s" if n != 1 else ""}</span>'
    items = "".join(
        f'<li class="vh-ch"><div class="vh-meta"><time datetime="{esc(c["date"])}">{fmt_date(c["date"])}</time>'
        f'<span class="vh-brand">{esc(b["name"])}</span><span class="vh-kind">{esc(KIND.get(c["kind"], (c["kind"] or "Change").capitalize()))}</span>{qn(c["questions"])}</div>'
        f'<p class="vh-src">{esc(c["source"])}</p><p class="vh-sum">{esc(c["summary"])}</p>'
        + (f'<a class="vh-link" href="{esc(c["href"])}">Visit {esc(b["host"])}{B.ARROW_R}</a></li>' if c.get("site") else
           f'<a class="vh-link" href="{esc(c["href"])}">See it on {esc(b["host"])}/changes{B.ARROW_R}</a></li>') for c, b in merged)
    body = f"""
<section class="story sn vh" data-scheme="paper">
  <header class="s-head sn-head">
    <div class="s-label">Verification</div>
    <h1 class="s-title">Every question, checked against its source.</h1>
    <p class="s-dek">Our brands check every question against the official handbook, manual or rule it comes from, and keep watching those sources for new editions.</p>
  </header>

  <div class="sn-wrap">
    <h2 class="sn-h2">Sources by brand</h2>
    <div class="vh-tw"><table class="vh-table">
      <thead><tr><th scope="col">Brand</th><th scope="col">Official sources</th><th scope="col">Monitored weekly</th><th scope="col">Checked by hand</th><th scope="col">Out of reach, checked by hand</th><th scope="col">Last updated</th></tr></thead>
      <tbody>{rows}{total_row}</tbody>
    </table></div>
    <ul class="ai-ul vh-key">
      <li><strong>Monitored weekly:</strong> an automated check compares the official source with the version we verified, and a person reviews any change it finds.</li>
      <li><strong>Checked by hand:</strong> a person checks the source. There is no automated check for it yet.</li>
      <li><strong>Out of reach, checked by hand:</strong> the source site blocks automated checks or cannot be read by one, so a person checks it by hand.</li>
    </ul>
{more_block}
  </div>

  <div class="sn-wrap">
    <h2 class="sn-h2">Latest changes</h2>
    <p class="sn-sub">The most recent updates across the portfolio, up to {PER_BRAND} per brand. Corrections to answer keys are published like any other change.</p>
    <ol class="vh-list">{items}</ol>
    <p class="sn-sub">Built from each brand's public verification file on {fmt_date(snap["fetchedAt"])}, and for the brands under More brands, from their own records.</p>
  </div>
</section>
"""
    ld = B.page_schema("WebPage", "Verification", "/verification/",
                       "How Oddly Sunny brands check questions against official sources, and the latest changes across the portfolio.", "Verification")
    return B.head_html("Verification: Sources and Changes | Oddly Sunny",
        "How Oddly Sunny brands check every question against official sources, how each source is watched, and the latest changes across the portfolio.",
        "/verification/", "home.jpg", ld) + B.header() + body + B.footer("paper")


def load_snapshot():
    if not os.path.exists(SNAPSHOT): return None
    with open(SNAPSHOT, encoding="utf-8") as f: return json.load(f)


def write_page(snap):
    B.write("verification/index.html", page_html(snap))


if __name__ == "__main__":
    if "--offline" in sys.argv:
        snap = load_snapshot()
        if not snap: sys.exit("no snapshot; run without --offline first")
    else:
        snap = fetch_all()
        if not snap["brands"]: sys.exit("no brand served /verification.json; page not written")
        with open(SNAPSHOT, "w", encoding="utf-8") as f: json.dump(snap, f, indent=1, ensure_ascii=False); f.write("\n")
    write_page(snap)
    print(f"wrote verification/index.html: {len(snap['brands'])} brands, snapshot {snap['fetchedAt']}")
