# DEPLOY — donut-brothers

Donut Brothers — new doughnut shop, 1098 University Ave, Dubuque, IA 52001. Opened mid-Nov 2026 (sellouts daily through first week and a half per press 2026-12-01). Built 2026-12-01 on card t_269e875e; facts-only from press/GBP/FB grounding (grounding.json 14 claims + check_facts.py: grounded email + 1 published phone, zero invented menu items/prices).

## Identity & product
- 9 template-v2 pages: index / menu / classic-donuts / fritters-bismarks / the-story / contact / privacy / 404 / thanks + style.css, og.png (1200px), favicon.svg, pixel.gif, sitemap.xml, robots.txt.
- Warm sugar-and-paper identity built from the shop's own vertical (press-named classes: cake, old-fashioned, long johns, fritters, twists, Bismarks; Paradigm Coffee Co. black coffee; "gone by nine" sellout rhythm). Prices never printed (press carries none).
- Demo host carries noindex/nofollow on every page (meta + X-Robots-Tag header proven); canonical/og:url/sitemap pinned to the -demo origin.
- Shop-identity-only copy: OnSmalltalk Media / Jarvis appear nowhere client-facing (footer = shop NAP only).

## Railway (co-host pattern — account project cap)
- Project: "honeyspell-cafe" dead-shell co-host project 5be9a2cb-4597-48ed-9368-e8fb587aa71b, workspace "Ramon Leon's Projects".
- Service: donut-brothers, id 3d193454-22ac-42e6-9787-db8ca6cc6008.
- Domain: 59773e0e-64c6-4ee8-8ad6-705f4e686b43 -> https://donut-brothers-demo.up.railway.app (ACTIVE, created 2026-12-01T15:31Z).
- Co-host gotcha hit this build: `railway up` zipped the linked dir against the wrong projectPath until the service projectPath was pointed at the shell; after fix, uploads deploy the full site.
- Teardown rule for co-hosted service: `railway service delete -s 3d193454-22ac-42e6-9787-db8ca6cc6008 -y` (GraphQL serviceDelete) — NEVER project delete (siblings share the shell).

## Env
- BREVO_API_KEY via `railway variable set --stdin` (xkeysib-onward extraction per label-prefix trap rule). Readback valueless by design; proven live (form relay queued).

## Form relay (server.js)
- POST /contact -> Brevo HTTP API v3 (fetch api.brevo.com/v3/smtp/email, header `api-key:`, htmlContent/textContent keys) — SMTP dead from Railway egress.
- Demo-stage TO = lane inbox jarvis+websites@onsmalltalk.com (MAIL_TO env flips to owner mailbox at delivery); 502 fallback copy prints owner email only — never the lane mailbox.
- 303 -> /thanks on success. Proof 2026-12-01: POST -> 303 Location /thanks; `CONTACT Donut Brothers {"ok":1,"mail_status":"queued",...}` in railway logs.
- Funnel canon: /open pixel logs `OPEN Donut Brothers {"t":...,"ua":...,"ts":<ISO>}` via URLSearchParams (no req.query); utm_ GETs log CLICK. Pixel contract proven: GET /open?t=<token> -> 200 image/gif 43 B.

## Acceptance evidence (2026-12-01, resume run 44x)
- `python3 /Users/rleon/sites/_verify.py public https://donut-brothers-demo.up.railway.app` -> PASS (fail [], warn []), 9 pages.
- live==local: curl+diff every route/asset vs disk -> byte-identical (13 files), against the 2026-12-01T17:02Z deploy (latest, post build_pages.py amendment).
- render_sweep.py 9 routes x desktop 1280 + mobile 390 = 18 shots: overflow 0px everywhere, iframes present where maps sit, console clean (only the 404 route's own status line); RESULT PASS.
- Vision sign-off: h1s all 1 per page; contact-sheet battery (OpenRouter google/gemini-3.7-flash after vision-router timeout; model id 2.5-flash retired) -> per-tile CLEAN x 9 desktop + CLEAN x 9 mobile, VERDICT: CLEAN both sheets (shots/donut-brothers/06-resign/vision-results.json).
- Pixel 200 image/gif 43 B; healthz 200; X-Robots-Tag noindex header present on /; form relay re-proven this run (303 + CONTACT ok=1 queued).

## Repo
- github.com/gnaritas/donut-brothers (public, no secrets; main). Push lane dirs only.

## Pitch
- t1 v6 arm (pilot coin sha256(slug)%2=0): "Your new website is live — Donut Brothers" -> contact@donutbrothersdbq.com (self-published on the shop's own FB Page intro). Founder bundle $249 once + $39/mo after 31-day trial. See send-envelope.json + pitch_registry row at send for msg_id/lines. Own domain donutbrothersdbq.com = owner-held Squarespace "Coming Soon" placeholder at dispatch AND at send — mid-DIY angle, no-site claim holds.
