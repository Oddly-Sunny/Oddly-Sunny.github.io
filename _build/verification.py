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
import os, re, sys, json, datetime, urllib.request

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


STATES = {"Alabama":"Ala.","Alaska":"Alaska","Arizona":"Ariz.","Arkansas":"Ark.","California":"Cal.","Colorado":"Colo.","Connecticut":"Conn.",
          "Delaware":"Del.","District of Columbia":"D.C.","Florida":"Fla.","Georgia":"Ga.","Hawaii":"Haw.","Idaho":"Idaho","Illinois":"Ill.",
          "Indiana":"Ind.","Iowa":"Iowa","Kansas":"Kan.","Kentucky":"Ky.","Louisiana":"La.","Maine":"Me.","Maryland":"Md.","Massachusetts":"Mass.",
          "Michigan":"Mich.","Minnesota":"Minn.","Mississippi":"Miss.","Missouri":"Mo.","Montana":"Mont.","Nebraska":"Neb.","Nevada":"Nev.",
          "New Hampshire":"N.H.","New Jersey":"N.J.","New Mexico":"N.M.","New York":"N.Y.","North Carolina":"N.C.","North Dakota":"N.D.",
          "Ohio":"Ohio","Oklahoma":"Okla.","Oregon":"Or.","Pennsylvania":"Pa.","Rhode Island":"R.I.","South Carolina":"S.C.","South Dakota":"S.D.",
          "Tennessee":"Tenn.","Texas":"Tex.","Utah":"Utah","Vermont":"Vt.","Virginia":"Va.","Washington":"Wash.","West Virginia":"W. Va.",
          "Wisconsin":"Wis.","Wyoming":"Wyo."}
LEGAL = re.compile(r"\b\d+\s*CFR\b|C\.F\.R\.|\bU\.?S\.?C\b|\bStat(s|utes)?\b|\bAnn\.|\bCode\b|\bRev\.|§|\bs\.\s*\d|\bTitle\s+\d|\bChapter\s+\d|\bAdmin(istrative)?\b|\bWAC\b|\bNRS\b|\bK\.S\.A\.")


def plain(title, agency=""):
    """Owner rule: no legal citations in copy. A statute or regulation title reads as "<State> law" or "Federal rules";
    anything else (a manual, a question pool, an outline) is shown as written."""
    if not title or not LEGAL.search(title): return title
    if re.search(r"\bCFR\b|C\.F\.R\.|\bU\.?S\.?C\b", title): return "Federal rules"
    for name in sorted(STATES, key=len, reverse=True):   # "West Virginia" before "Virginia"
        abbr = STATES[name]
        if re.search(r"\b" + re.escape(name) + r"\b", title + " " + (agency or "")) or title.startswith(abbr + " "):
            return f"{name} law"
    return "State law"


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


def has_changes_page(host):
    """True if the brand site serves a /changes/ page (HTML, 200). Brands without one get links to their home page."""
    req = urllib.request.Request(f"https://{host}/changes/", headers={"User-Agent": "oddlysunny-build/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status == 200 and "html" in r.headers.get("Content-Type", "")
    except Exception:
        return False


def normalize(slug, host, data, changes_page=True):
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
        if changes_page:
            href, site = f"https://{host}/changes/{anchor}", False
        else:   # no /changes/ page: link the change's own page on the brand site, else its home page
            rel = c.get("href") if isinstance(c.get("href"), str) and c["href"].startswith("/") else "/"
            href, site = f"https://{host}{rel}", True
        changes.append({"date": c["date"], "order": i, "source": plain(source_title(c, by_id, by_slot), (by_id.get(c.get("source")) or {}).get("agency", "")),
                        "kind": c.get("kind"), "summary": c["summary"], "questions": c.get("questions"),
                        "href": href, "site": site})
    changes.sort(key=lambda x: (x["date"], -x["order"]), reverse=True)
    since = (datetime.date.today() - datetime.timedelta(days=90)).isoformat()
    return {"slug": slug, "name": B.BY[slug]["name"], "host": host, "updatedAt": data.get("updatedAt"), "changesPage": changes_page,
            "total": len(sources), "counts": counts,
            # every logged change entry, and those dated in the 90 days before the fetch (homepage diagram hover card)
            "changesTotal": len(changes), "changes90": sum(1 for c in changes if c["date"] >= since),
            # questions touched by corrections and new-edition updates (retired questions are not counted)
            "questionsUpdated": sum(c.get("questions") or 0 for c in changes if c.get("kind") in ("correction", "source-update")),
            "lastChange": changes[0]["date"] if changes else None,
            "changesOnLastDay": sum(1 for c in changes if changes and c["date"] == changes[0]["date"]),
            "questionsOnLastDay": sum(c.get("questions") or 0 for c in changes if changes and c["date"] == changes[0]["date"]),
            "changes": changes[:LAST_N]}


def fetch_all():
    brands, excluded = [], []
    for slug, host in BRAND_HOSTS:
        data, why = fetch(host)
        if data is None:
            excluded.append({"name": B.BY[slug]["name"], "host": host, "reason": why})
            print(f"  skip {host}: {why}")
            continue
        n = normalize(slug, host, data, has_changes_page(host))
        print(f"  ok   {host}: {n['total']} sources {n['counts']}, {len(data.get('changes') or [])} changes, updated {n['updatedAt']}")
        brands.append(n)
    return {"fetchedAt": datetime.date.today().isoformat(), "brands": brands, "excluded": excluded}


def fmt_date(d):
    try: return datetime.date.fromisoformat(d[:10]).strftime("%b %-d, %Y")
    except (ValueError, TypeError): return B.esc(str(d or ""))


MORE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "verification_more.json")
PER_BRAND = 3   # latest-changes list: at most this many entries per brand, so the list shows the whole portfolio


def load_published_notes():
    """What-we-track line + last-checked date for brands that publish /verification.json (hand-kept)."""
    if not os.path.exists(MORE_FILE): return {}
    with open(MORE_FILE, encoding="utf-8") as f: return json.load(f).get("published", {})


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
    notes = load_published_notes()
    merged = sorted(((c, b) for b in brands + more for c in b["changes"][:PER_BRAND]),
                    key=lambda cb: (cb[0]["date"], -order[cb[1]["slug"]], -cb[0]["order"]), reverse=True)[:LAST_N]
    def latest(b):
        """'Nov 27, 2026: 40 updates covering 56 questions. Latest: ...' from the brand's newest day of changes."""
        ch = b["changes"]
        if not ch: return "No change needed"
        day = [c for c in ch if c["date"] == ch[0]["date"]]
        n_all = b.get("changesOnLastDay", len(day)); q = b.get("questionsOnLastDay", sum(c.get("questions") or 0 for c in day))
        if n_all > 1:
            cover = f" covering {q:,} question{'s' if q != 1 else ''}" if q else ""
            return f'{fmt_date(ch[0]["date"])}: {n_all} updates{cover}. Latest: {esc(ch[0]["summary"])}'
        return f'{fmt_date(ch[0]["date"])}: {esc(ch[0]["summary"])}'
    all_rows = [(b["slug"], b["name"], b["host"], notes.get(b["slug"], {}).get("tracks", ""), notes.get(b["slug"], {}).get("lastChecked") or b["updatedAt"], latest(b), f"https://{b['host']}/changes/" if b.get("changesPage", True) else f"https://{b['host']}/") for b in brands]
    all_rows += [(m["slug"], m["name"], m["host"], m["tracks"], m["lastChecked"], latest(m), f"https://{m['host']}/") for m in more]
    all_rows.sort(key=lambda r: B.PRODUCTS.index(B.BY[r[0]]))
    brand_rows = "".join(
        f'<tr id="{slug}"><th scope="row"><a href="{href}">{esc(name)}</a><span>{esc(host)}</span></th>'
        f'<td class="vh-tw-txt">{esc(tracks)}</td><td>{fmt_date(checked)}</td><td class="vh-tw-txt">{upd}</td></tr>'
        for slug, name, host, tracks, checked, upd, href in all_rows)
    def qn(n):
        if not n: return ""   # None or 0 (a study-page update that touched no questions)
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
    <p class="sn-sub">A weekly check watches each brand's official sources, and a person reviews every change it finds. Here is what each brand tracks and its latest update.</p>
    <div class="vh-tw"><table class="vh-table vh-more">
      <thead><tr><th scope="col">Brand</th><th scope="col">What we track</th><th scope="col">Last checked</th><th scope="col">Latest update</th></tr></thead>
      <tbody>{brand_rows}</tbody>
    </table></div>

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
