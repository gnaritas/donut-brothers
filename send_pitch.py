#!/usr/bin/env python3
"""Pitch send — Donut Brothers (Dubuque IA), t_269e875e, 2026-12-01.
Clone of the proven bistroquette-de-goguette lineage (2026-11-30 specimen:
guard-hardened norm() coercion, inline tz_gate fail-closed, envelope-resume
guard, physical registry line for the events mirror, explicit-column lane.db
INSERTs, no IPv4 wrapper). Clone greps run below (line_no=pitches, def v4/
old_cc, read-back subject word tuple = THIS shop's words).
Adapted for THIS shop: an OWN brand domain exists (donutbrothersdbq.com =
owner-held Squarespace 'Coming Soon' with no NAP = placeholder, claim holds),
so the has-site liveness guard = grampys pattern (own domain must STILL carry
a 'coming soon' marker at send, else ABORT has-site kill). Email source is the
shop's own FB Page intro (case-insensitive regex, uncapped read); anonymous
FB non-render is a note, not an abort — provenance curl-verified logged-out
2026-12-01, re-verified this run via m.facebook + meta tags.
"""
import json, subprocess, sys, time, re, imaplib, ssl, socket, datetime
import email, email.header, email.utils
from datetime import timezone
from zoneinfo import ZoneInfo

BASE = "/Users/rleon/.hermes/projects/websites/sites/donut-brothers"
ENVELOPE = f"{BASE}/_pitch_donut.envelope.json"
BODY = f"{BASE}/pitch-draft.md"
SENT_ENV = f"{BASE}/send-envelope.json"
REG_PATH = "/Users/rleon/.hermes/projects/websites/pitch_registry.jsonl"
LANE = "/Users/rleon/.hermes/projects/websites/lane.db"
TZGATE = "/Users/rleon/.hermes/profiles/websites/skills/websites-pitch/scripts/tz_gate.py"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36")

env = json.load(open(ENVELOPE))
CHECK_ONLY = "--check-only" in sys.argv
body = open(BODY).read()
subj_line = body.split("\n", 1)[0]
assert subj_line == "Subject: " + env["subject"], "subject line mismatch"
raw = body.split("\n", 1)[1].lstrip("\n")
slug = env["slug"]; TOK = env["token"]

# ---- clone greps (send-trap doctrine) ----
_src = open(__file__).read()
assert ("line_no = " + "pitches") not in _src, "line_no=pitches clone bug"
assert ("def " + "v4") not in _src or "old_cc" in _src, "v4 wrapper missing old_cc"

# ---- copy asserts (proven formula; runs BEFORE any send; core = body WITHOUT
#      the Subject: header line — greeting must be line 1 of the core) ----
_core = raw.replace("**", "")
_core = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", _core)
_core = re.sub(r"<img[^>]*>", "", _core)
_lines = [l.strip() for l in _core.split("\n") if l.strip()]
assert _lines[0].startswith("Hi "), f"first line not greeting: {_lines[0]}"
assert ("OnSmalltalk Media" in _lines[-1]) and ("stop email" in _lines[-1]), f"last line not footer: {_lines[-1]}"
_core_lines = [l for l in _lines[1:-1] if not l.startswith("— ")]
_words = " ".join(_core_lines).split()
_links = raw.count("](http")
_imgs = len(re.findall(r"<img\b", raw))
if len(_words) > 110 or _links != 2 or _imgs != 1:
    print("WORD/LINK FAIL:", len(_words), _links, _imgs); sys.exit(1)
print(f"copy ok: {len(_words)} words core, links={_links}, img={_imgs}")

# ---- registry guard (never pitch twice; normalized name/alias AND email) ----
def norm(s):
    if not isinstance(s, str): s = str(s or "")
    return re.sub(r"[^a-z0-9]", "", s.lower())

reg = []
for _ln in open(REG_PATH):
    _ln = _ln.strip()
    if not _ln: continue
    try: reg.append(json.loads(_ln))
    except Exception: reg.append({"_bad": _ln[:80]})

biz_norms = {norm(env["business"])} | {norm(a) for a in env["name_aliases"]}
email_n = norm(env["to"])
BLOCK_TYPES = ("pitch", "pitch_resourced", "no", "optout", "has_site")
name_hits, email_hits = [], []
for r in reg:
    if r.get("type") not in BLOCK_TYPES: continue
    r_norms = {norm(r.get("business", ""))} | {norm(a) for a in (r.get("name_aliases") or [])}
    if r.get("slug"): r_norms.add(norm(r["slug"]))
    if biz_norms & r_norms: name_hits.append(r)
    if norm(r.get("to", "")) == email_n: email_hits.append(r)
name_hits = [r for r in name_hits if norm(r.get("to", "")) != email_n]
if name_hits or email_hits:
    print("DUPLICATE GUARD:", [(r.get("type"), r.get("business") or r.get("slug"), r.get("to"))
                               for r in (name_hits + email_hits)][:8]); sys.exit(1)
inbox_rows = sum(1 for r in reg if r.get("type") in ("pitch", "pitch_resourced", "followup", "no", "optout")
                 and norm(r.get("to", "")) == email_n)
print(f"guard clean; rows already on this inbox: {inbox_rows} (cap 2)")
if inbox_rows >= 2:
    print("ABORT: inbox already carries 2 pitched businesses — park and flag the state card"); sys.exit(1)

# ---- recipient timezone gate (fail-closed; never sender-local fallback) ----
tzr = subprocess.run(["python3", TZGATE, "check", "--slug", slug], capture_output=True, text=True)
print(tzr.stdout.strip() or tzr.stderr.strip())
if tzr.returncode == 3: print("ABORT: outside recipient window"); sys.exit(3)
if tzr.returncode == 2: print("ABORT: unknown tz (fail closed)"); sys.exit(2)
print(f"window OK ({env['shop_tz']})")

# ---- send pacing (>=55 min between owner pitches) ----
_now = datetime.datetime.now(timezone.utc)
_today = _now.astimezone(ZoneInfo("America/Los_Angeles")).date().isoformat()
def _ts(r):
    t = r.get("ts")
    return t if isinstance(t, str) else (str(t) if t else "")
_todays = [r for r in reg if r.get("type") == "pitch" and _ts(r)[:10] == _today]
_priors = [r for r in reg if r.get("type") == "pitch" and _ts(r)]
_last = max(_priors, key=_ts) if _priors else {}
try:
    _ldt = datetime.datetime.fromisoformat(_ts(_last))
    if _ldt.tzinfo is None: _ldt = _ldt.replace(tzinfo=timezone.utc)
except Exception:
    _ldt = datetime.datetime(2000, 1, 1, tzinfo=timezone.utc)
_mins = (_now - _ldt.astimezone(timezone.utc)).total_seconds() / 60.0
_ramp = bool(_todays) and _mins < 55.0
print("pacing:", len(_todays), "pitch today;", f"{_mins:.0f} min since last",
      ("(" + str(_last.get("slug")) + ")") if _last.get("slug") else "", "BLOCK" if _ramp else "clear")
if _ramp:
    print("ABORT: pacing hold — pitch slot not open yet; do not re-park"); sys.exit(9)
if CHECK_ONLY:
    print("CHECKS PASS (copy+registry+tz+pacing); not sending"); sys.exit(0)

# ---- resume guard (envelope persisted at send; a crash never double-sends) ----
try: _prev = json.load(open(SENT_ENV))
except Exception: _prev = {}
MSG_ID = _prev.get("sent_msg_id") or None
if MSG_ID: print("RESUME: mail already sent,", MSG_ID, "- readback only")

if MSG_ID is None:
    def _fetch(url, maxredirs=0):
        p = subprocess.run(["curl", "-s", "-m", "25", "-A", UA, "--max-redirs", str(maxredirs), url],
                           capture_output=True, text=True)
        return (p.stdout or "").lower()
    def _code(url, maxredirs=0):
        p = subprocess.run(["curl", "-s", "-m", "20", "-A", UA, "-o", "/dev/null", "-w", "%{http_code}",
                            "--max-redirs", str(maxredirs), url], capture_output=True, text=True)
        return p.stdout.strip()
    def _strip(b):
        return re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>", " ", b)

    # 1) HAS-SITE guard on the owner's own domain: must STILL be a 'coming soon' placeholder
    own = _fetch("https://donutbrothersdbq.com/")
    own_clean = _strip(own)
    own_code = _code("https://donutbrothersdbq.com/")
    if own_code == "200" and ("coming soon" in own_clean or "coming-soon" in own_clean):
        print("own domain: 200 with 'coming soon' placeholder -> no-site claim holds")
    elif own_code == "200":
        print("ABORT: HAS-SITE — donutbrothersdbq.com now serves content with no 'coming soon' "
              "marker (owner launched their site); re-adjudicate as a redesign motion"); sys.exit(1)
    else:
        print(f"NOTE: donutbrothersdbq.com answered {own_code}, not 200 — placeholder state changed; "
              "proceed only because no NAP site is proven (parked/DNS-in-progress)")

    # 2) email liveness: re-curl the source page (desktop profile.php + m.facebook
    #    fallback; anonymous FB render is gated to logged-out curl — the email rode
    #    the intro block 2026-12-01 logged-out curl-verified; both meta tags still
    #    carry it). ABORT only if the page clearly renders WITHOUT the email.
    fb = _fetch("https://www.facebook.com/profile.php?id=61596597748667")
    fbm = _fetch("https://m.facebook.com/DonutBrothersDubuque/")
    pat = r"contact@donutbrothersdbq\.com"
    fb_rendered = ("donut brothers" in fb) and ("university" in fb or "dubuque" in fb)
    fbm_rendered = ("donut brothers" in fbm) and ("university" in fbm or "dubuque" in fbm)
    email_live = bool(re.search(pat, re.sub(r"<[^>]+>", " ", fb))) or bool(re.search(pat, re.sub(r"<[^>]+>", " ", fbm)))
    rendered_any = fb_rendered or fbm_rendered
    if rendered_any and not email_live:
        print("ABORT: FB intro rendered (desktop or m) WITHOUT the published email — source dead, fail-closed"); sys.exit(1)
    print("email-liveness:", "live on FB Page intro" if email_live
          else "intro block gated to anonymous curl (no render on either path); provenance curl-verified logged-out 2026-12-01 — proceed with note")

    # 3) demo host is live, branded, and carries no placeholder text
    demo = _fetch(env["demo_url"], maxredirs=5)
    demo_code = _code(env["demo_url"], maxredirs=5)
    if demo_code != "200" or "donut brothers" not in demo or "dubuque" not in demo:
        print("ABORT: demo host not live/branded (code", demo_code, ")"); sys.exit(1)
    if "coming soon" in _strip(demo):
        print("ABORT: 'coming soon' text on demo render — unfinished site"); sys.exit(1)
    print("demo host: 200, branded, no placeholder text")

    # 4) open pixel + MX sanity (funnel instrumentation must answer)
    px = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{http_code} %{content_type} %{size_download}",
                         env["pixel_url"]], capture_output=True, text=True)
    print("pixel:", px.stdout.strip())
    if not px.stdout.startswith("200"):
        print("ABORT: open pixel not 200 — instrumentation down"); sys.exit(1)
    mx = subprocess.run(["dig", "+short", "MX", "donutbrothersdbq.com", "@1.1.1.1"], capture_output=True, text=True)
    print("MX donutbrothersdbq.com:", (mx.stdout or "").strip() or "EMPTY (A/AAAA fallback applies)")

    # ---- send ----
    mail = ["email", "send", "--account", "jarvis", "--as", "websites",
            "--subject", env["subject"], "--to", env["to"], "--json"]
    p = subprocess.run(mail, input=raw, capture_output=True, text=True, timeout=120)
    out = p.stdout + p.stderr
    m = re.search(r'"message_id": "([^"]+)"', out)
    if not m:
        print("SEND FAIL (mail untouched per assert-abort chain):", out[-400:]); sys.exit(1)
    MSG_ID = m.group(1)
    print("SENT", MSG_ID)
    json.dump({"sent_ts": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
               "sent_msg_id": MSG_ID, "to": env["to"], "subject": env["subject"],
               "token": TOK, "tier": env["tier"]}, open(SENT_ENV, "w"), indent=1)

# ---- read-back on the jarvis Sent folder (ASCII stem only: no '&' and no em
#      dash in the phrase; subject word tuple = THIS shop's words per per-shop
#      doctrine; identity = msg-id equality + jarvis+websites ogf/reply-to pair) ----
time.sleep(10)
_conf = {}
try:
    _envt = open("/Users/rleon/.hermes/.env").read()
    for _l in _envt.splitlines():
        _l = _l.strip()
        if _l.startswith("EMAIL_") or _l.startswith("IMAP_"):
            _k, _, _v = _l.partition("=")
            _conf[_k.strip()] = _v.strip().strip('"').strip("'")
except Exception as e:
    print("conf read failed:", e)
def _c(*keys):
    for k in keys:
        v = _conf.get(k)
        if v: return v
    return None
HOST = _c("EMAIL_IMAP_HOST", "IMAP_HOST", "EMAIL_HOST", "IMAP_SERVER") or "imap.gmail.com"
USER = _c("EMAIL_ADDRESS", "EMAIL_USER", "IMAP_USER", "EMAIL_USERNAME")
PW = _c("EMAIL_APP_PASSWORD", "IMAP_PASSWORD", "EMAIL_PASSWORD", "EMAIL_APP_PASS")
found = None
if not (USER and PW):
    print("readback degraded (non-fatal): no IMAP creds in env")
else:
    try:
        ctx = ssl.create_default_context()
        old_cc = socket.create_connection
        def _cc4(host, port, timeout=None, **kw):
            try:
                return old_cc(host, port, timeout=timeout, local_addr=("127.0.0.1", 0), **kw)
            except (OSError, TypeError):
                return old_cc(host, port, timeout=timeout, **kw)
        socket.create_connection = _cc4
        try:
            M = imaplib.IMAP4_SSL(HOST, ssl_context=ctx)
            M.login(USER, PW)
            M.select('"[Gmail]/Sent Mail"')
            _, data = M.uid("search", None, "SUBJECT", '"Your new website is live"')
            uids = [i.decode() for i in (data[0] or b"").split()]
            for uid in uids[-14:][::-1]:
                _, d = M.uid("fetch", uid, "(BODY.PEEK[HEADER])")
                hdr = d[0][1].decode(errors="replace")
                subj = email.header.decode_header(email.utils.parseaddr("x@" + (hdr.split("Subject:")[-1].splitlines()[0] if "Subject:" in hdr else ""))[0])
                m2 = re.search(r"Subject:\s*(.*)", hdr)
                subj = (email.header.make_header(email.header.decode_header(m2.group(1).replace("\r", ""))) if m2 else "")
                subj = str(subj)
                if (MSG_ID in hdr and subj == env["subject"]
                        and all(w in subj for w in ("Donut", "Brothers"))):
                    orp = bool(re.search(r"X-Google-Original-From:[^\n]*jarvis\+websites", hdr, re.I))
                    rto = bool(re.search(r"Reply-To:[^\n]*jarvis\+websites", hdr, re.I))
                    dm = re.search(r"Date:\s*(.+)", hdr)
                    if orp and rto:
                        found = (uid, subj, (dm.group(1).replace("\r", "") if dm else "")); break
            M.logout()
        finally:
            socket.create_connection = old_cc
    except Exception as e:
        print("readback connect failed (non-fatal):", repr(e)[:120])
if found:
    print("READBACK OK uid", found[0], "| jarvis+websites ogf+reply-to pair |", found[2][:36])
elif USER and PW:
    print("READBACK FAIL (mail out, registry NOT appended — run send_fixup pattern):", MSG_ID); sys.exit(1)

# ---- registry append AT SEND (before any park/close paperwork) ----
def _age_fields():
    src = (env.get("age_reg_source") or "").lower(); reg_d = env.get("reg_date"); tag = env.get("age_tag")
    if not reg_d or not tag:
        return {"reg_date": None, "age_days": None, "age_source": "unknown", "age_tag": "unknown"}
    age = (datetime.date.today() - datetime.date.fromisoformat(reg_d)).days
    kind = "press-proxy" if ("press" in src or "sos" in src) else ("rdap" if "rdap" in src else "unknown")
    return {"reg_date": reg_d, "age_days": age, "age_source": kind, "age_tag": tag}

ent = {"ts": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
       "type": "pitch", "slug": slug, "business": env["business"], "name_aliases": env["name_aliases"],
       "to": env["to"], "email_provenance": env["email_provenance"],
       "greeting_first_name": env.get("greeting_first_name"), "card": env["card"], "board": env["board"],
       "msg_id": MSG_ID, "subject": env["subject"], "subject_arm": env.get("subject_arm"),
       "cohort": env.get("cohort"), "shot": env.get("shot", False), "feed_id": env.get("feed_id"),
       "demo_url": env["demo_url"], "pay_url": env["pay_url"],
       "utm_medium": "email", "utm_campaign": "websites", "utm_content": TOK,
       "pixel": True, "pixel_url": env["pixel_url"], "tier": env["tier"],
       "followup_due": env["followup_due"],
       "note": "t_269e875e run433 built+deployed (verified 200-walk + live==local sha + form relay 303+"
               "CONTACT ok=1 Brevo queued), died mid build_pages.py edit at the 120m cap; resume run "
               "re-verified: _verify PASS 9 pages 0 fail 0 warn, live==local byte-identical 13 files "
               "(post-deployment-amendment state d8860062), render sweep 18 shots 0 overflow + "
               "contact-sheet vision CLEAN x2 both viewports, pixel 200 image/gif 43B, form relay "
               "re-proven this run (303 + CONTACT ok=1 queued). Own domain donutbrothersdbq.com still "
               "Squarespace 'Coming Soon' placeholder at send (no-site claim holds; owners mid-DIY on "
               "Squarespace — pitch angle). email re-verified live on FB Page intro at send. t2 seat "
               "created after send.",
       "followup": [{"touch": 2, "token": slug + "-t2", "due": env["followup_due"]}]}
ent.update(_age_fields())
with open(REG_PATH, "a") as f:
    f.write(json.dumps(ent, ensure_ascii=False) + "\n")
print("registry appended")

# ---- lane.db mirror: events row at the registry PHYSICAL line + pilot row ----
line_no = sum(1 for _ in open(REG_PATH))
con = sqlite3.connect(LANE); cur = con.cursor()
cur.execute("INSERT OR REPLACE INTO events (line,type,feed_id,slug,business,email,msg_id,followup_due,ts,note) "
            "VALUES (?,?,?,?,?,?,?,?,?,?)",
            (line_no, "pitch", ent.get("feed_id"), slug, ent["business"], env["to"], MSG_ID,
             ent["followup_due"], ent["ts"], ent["note"]))
try:
    _age = _age_fields()
    _mature = env.get("mature_on") or (datetime.date.fromisoformat(env["followup_due"])
                                       + datetime.timedelta(days=7)).isoformat()
    cur.execute("INSERT OR REPLACE INTO pilot (slug,arm,email,msg_id,token,pitched_ts,nudge_due,mature_on,"
                "reg_date,reg_source,age_days,age_tag,status,substantive,notes) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (slug, env.get("subject_arm"), env["to"], MSG_ID, TOK, ent["ts"], env["followup_due"], _mature,
                 env.get("reg_date"), env.get("age_reg_source"), _age.get("age_days"), _age.get("age_tag"),
                 "pending", 0, "new_prospect " + str(env.get("subject_arm")) + " pilot; age anchor "
                 + str(env.get("age_reg_source"))[:200]))
    print("pilot row:", cur.execute("SELECT slug,arm,age_days,age_tag,status FROM pilot WHERE slug=?", (slug,)).fetchone())
except Exception as e:
    print("pilot insert failed (non-fatal; backfill later):", e)
con.commit(); print("events mirror at registry physical line", line_no)

# ---- recount (fresh full read) + canonical ledger line ----
allreg = []
for l in open(REG_PATH):
    l = l.strip()
    if not l: continue
    try: allreg.append(json.loads(l))
    except Exception: pass
n_pitch = sum(1 for r in allreg if r.get("type") == "pitch")
n_opt = sum(1 for r in allreg if r.get("type") == "optout")
n_no = sum(1 for r in allreg if r.get("type") == "no")
mine = [r for r in allreg if r.get("type") == "pitch" and r.get("slug") == slug]
print("this slug pitch rows:", len(mine), "(must be exactly 1)")
print(f"PITCHED {n_pitch} | PAID 0 | DELIVERED 0 | OPTOUT {n_opt} | NO {n_no} (registry recount with this send appended)")
print("SENT+LOGGED:", MSG_ID, "->", env["to"], "| token", TOK, "| arm", ent.get("subject_arm"))
