# Sharpline Renovation & Woodworks — handoff notes

Everything a fresh session needs. `README.md` covers day-to-day operation;
this file covers context, decisions and traps.

Last updated: 2026-11-22.

## 1. The business

- **Sharpline Renovation & Woodworks** (the old name "Sharpline Woodworks" is
  only the second domain and the Gmail address).
- Owner **Charles Zeka** (founder card photo: glove selfie, `raw/new3/`): 15+ years, ran his own workshop before Sharpline,
  team of 4 permanent + contractors. Selling point: trustworthy, fixed price,
  does the right job until the client is happy.
- Workshop address, written exactly as on the Google Business Profile (owner,
  2026-12-01): **4 7th Ave, Maitland, Cape Town, 7405** (in the 7th Avenue
  Business Park). Use this exact form everywhere (site, schema, directories).
- Opening hours (as on the Google profile): Mon–Sat 07:00–20:00, Sun 10:00–19:00.
- Google Business Profile verified (2026-12-01); the footer of every page links to
  it ("Google reviews"). Copy-paste listing text: `docs/BUSINESS-LISTING.md`.
- Phone and WhatsApp: **+27 67 617 7735** (one number, one line on the site).
- Email shown on the site: **sharplinewoodworks1@gmail.com** (no domain mailbox yet).
- Works anywhere in South Africa; suburb pages are examples of recent work areas.

## 2. Live setup

- Live: https://sharplinerenovation.co.za (GitHub Pages, HTTPS enforced,
  certificate auto-renews). `www` redirects to the bare domain.
- `sharplinewoodworks.co.za` 301-redirects to the main domain (HOSTAFRICA
  "Domain Redirects").
- DNS at HOSTAFRICA (client area → Domains → DNS Management → Domains DNS):
  4 A records `@` → 185.199.108–111.153, CNAME `www` → `dri-boop.github.io.`.
  Leave the mail/ftp/NS/spf records alone.
- Repo: `Dri-boop/sharpline-website` (public), same GitHub account as GridPulse.
  `.github/workflows/pages.yml` deploys `site/` on every push to `main`.
  Since 2026-11-23 it has separate `build` and `deploy` jobs: the one-job version
  kept failing with "No artifacts named github-pages" (deploy looked 0.6 s after
  upload). If a deploy still fails, start a fresh run (workflow_dispatch); don't
  re-run the failed job.
- GitHub auth on this PC: Git Credential Manager (token has repo + workflow).
  GitHub CLI is not installed; the REST API with the GCM token works.
- Domain change: `python tools/set_domain.py <domain>` (also needs the Pages
  custom domain set through the API or repo settings).
- This PC prints `nslookup` output in French ("Nom", "Adresses").

## 3. Website structure (website session)

- `site/index.html` home page; `site/main.js` home script (WhatsApp links,
  gallery filters/lightbox, quote form → WhatsApp, areas toggle);
  `site/area.js` suburb-page script; `site/styles.css` all styles.
- `tools/build_areas.py` generates `site/areas/<slug>/`, the areas hub, the
  home "Recent work areas" box (half shown, "Show all" toggle) and
  `sitemap.xml` from `tools/areas_data.py`. Far areas (`far=True`, region
  "Beyond Cape Town") show no drive time.
- `brand/` logo PNGs (Gmail profile, signature, white). `google-business-photos/`
  (gitignored) is the drag-and-drop set for the Business Profile.
- Design: brutalist concrete × timber; fonts Unbounded (headlines, labels) and
  Manrope (body); colours ink #1b1a18, timber #b47a43, crayon #e0531c,
  sawdust #ece2cc; saw-tooth motif. Headline alternates "wood" (brown) /
  "renovation" (grey).

## 4. Photos

- Originals in `raw/` (gitignored): WhatsApp zips, `new pic/`, `newpic2/`,
  `shots/` = Charles's WhatsApp screenshots that label each job's location.
- Site copies: `site/img/<category>-NN.jpg` (1400px) + `-sm.jpg` (640px).
  Categories: kitchen, wardrobe, doors, furniture, tv, floor, outdoor, reno, site.
- Caption format: `<figcaption class="mono">Caption <span>· Suburb</span></figcaption>`;
  no span when the location isn't confirmed.
- **Trap:** contact-sheet numbering once mislabelled 8 photos. Always render
  an audit sheet (image + filename + caption) before publishing.
- Gallery shows 16 hand-picked lead photos first (hot-tub surround is 3rd).

## 5. Decisions

- No prices; "How it works" (4 steps, ending "Price locked"). The orange "Our price is our price" banner was removed site-wide on 2026-11-23 at the owner's request.
- Quotes 24/7; payment split 50/40/10 and 12-month guarantee are still
  placeholders until Charles confirms.
- Quote form opens WhatsApp with the details (no email backend on GitHub Pages).
- Facebook/Instagram links removed; footer shows WhatsApp only.

## 6. SEO stream (SEO session)

- `seo/` = local clone of the **private** repo `Dri-boop/sharpline-seo-reports`
  (ignored by the website's git; report data never goes into the public repo,
  whose files, Actions logs and artifacts anyone can read).
  - `seo/scripts/pull_reports.py`: Search Console + GA4 Data API, last 28 days vs
    previous 28, plus last 7 days vs previous 7 and plain-English recommendations;
    writes `reports/<date>/report.md`, `summary.md`, `data.json`, `reports/LATEST`.
    Test offline: `python seo/scripts/pull_reports.py --sample --out seo/sample`.
  - `seo/.github/workflows/seo-pull-reports.yml`: every Monday 04:00 UTC; commits
    the report and opens issue "Weekly reach report - <date>" (GitHub emails it). Needs secret `GOOGLE_SERVICE_ACCOUNT_JSON` and
    variable `GA4_PROPERTY_ID` (property number, not the G- ID) there.
- `.claude/skills/seo-update/SKILL.md` (website repo): instructions for the
  Claude routine **"Sharpline fortnightly SEO review"**
  (`trig_019Xo8eBPhYvBhbUwXzCg2Vf`, 2nd + 16th, 06:00 UTC). It opens one PR on a
  `claude/seo-<date>` branch, never pushes to main.
- `.claude/skills/seo-weekly/SKILL.md`: routine **"Sharpline weekly reach review"**
  (`trig_01ND7eRyteMeL6BRGMZojAck`, Monday 07:00 UTC) comments up to 5
  recommendations on the weekly issue; changes nothing.
- Both routines are **paused** until the owner
  adds the Claude GitHub App to `sharpline-seo-reports`; then add that repo as a
  routine source and enable it.
- Area page titles/descriptions (2026-12-12, for clicks): "Renovations & Carpenter in
  <suburb> | Sharpline" + "Kitchens, cupboards, doors and floors/decks in <suburb>. Free
  site visit, written fixed-price quote, workshop N min away in Maitland. WhatsApp us
  photos." Compare CTR in the weekly report from 2026-12-21 on.
- Service pages (2026-12-25, owner's request): `/kitchens/`, `/built-in-cupboards/`, `/doors/`,
  `/decks/`, `/wooden-floors/`, `/custom-furniture/`, `/tv-units/`, `/attic-conversions/`; content in
  `SERVICES` in `tools/services_data.py`. Compare their impressions about one month after publishing.
  Door photos that show a house number (doors-02, 03, 06) are left out on purpose.
- Kitchens pages (2026-12-25, owner's request): `/kitchens/`, `/areas/durbanville/kitchens/`,
  `/areas/bellville/kitchens/`; content in `tools/services_data.py`, built by `build_areas.py`.
  Suburb + service pages only where Search Console shows real searches (these two had 140
  kitchen impressions in 28 days), each with its own text, photos and FAQs. Do not add one
  for every suburb: Google treats near-copies as doorway pages.
- Analytics: `site/analytics.js` (GA4, Consent Mode; NO cookie banner since 2026-11-22 at the owner's request:
  analytics on by default, opt-out button `data-analytics-optout` on the privacy page; `GA_ID` = `G-QT5TJW291V`, live since
  2026-11-21; the owner's GTM container GTM-NVCR8Z3L points to the same ID but is NOT
  loaded, to avoid double counting); events `whatsapp_click`, `phone_click`,
  `quote_form_submit`. Privacy page generated by `privacy_page()` in
  `tools/build_areas.py`. Per-suburb `title`/`description` overrides in
  `areas_data.py`.
- Search Console: Domain property `sc-domain:sharplinerenovation.co.za`, TXT at
  HOSTAFRICA next to the existing spf TXT.
- Owner's step-by-step guide: `docs/GOOGLE-SETUP.md`.

## 7. Open items

- Confirm postcode, payment split, guarantee, languages.
- Google Business Profile: verification pending (video likely).
- More suburb confirmations from Charles → add `real_photos` and rebuild.

## 8. Website status (2026-11-21, end of the first build session)

- Confirmed by the owner: payment split 50/40/10, 12-month workmanship
  guarantee, site-work hours Mon–Fri 07:30–17:00 / Sat 08:00–13:00,
  postcode 7405. Do not mention languages or where Charles is from.
- Google Business Profile: https://maps.app.goo.gl/niwRVW97kVKSbcyAA (contact
  line, workshop "Get directions", JSON-LD `sameAs`/`hasMap` on all pages).
- "References from past clients available on request" is on the site
  (Who we are, contact section).
- Copy was tightened site-wide on request; keep new copy short.
- No Facebook page yet (later).
- "Who we are" has a team carousel (`.team-track`, script in `main.js`):
  stools photo first (`team-05`, owner's choice; caption "Charles with a team member and a customer"), then
  team-charles and team-01..04. More team photos can be added as slides.
- Header has no "Pricing" link (owner's request).
- Area pages (template in `build_areas.py`): intro = `homes` text + "We're often
  asked for <jobs>"; no facts bar (owner: "dont add this on the area pages");
  work photos straight under the hero; no "Homes in" block and no fixed-price banner.
- Area pages must stay clearly different (Google indexing, asked by the SEO
  session 2026-11-26): each has a "Working in <suburb>" paragraph and 2 own FAQs
  from `tools/areas_local.py` (general local facts only; jobs named only where
  real_photos confirm them), plus the suburb FAQ in `areas_data.py` and, for 28
  suburbs, extra FAQs from `tools/areas_text.py` (SEO session; only questions the
  page doesn't already answer). No shared service descriptions or generic FAQs.
  Measured 2026-11-26 (difflib, 150 pairs): two pages share 33% of their words on
  average, 44% at most (was 73-83%). Never add a second text block that repeats
  the local text. New suburbs need a LOCAL entry or the build fails.
- Pallet beds (`furniture-13`, `furniture-19`): never on area pages and never
  near the top of the home gallery (owner: not our best work).
- Home page sections: 01 What we build, 02 How it works (4 steps + notes +
  Charles's staircase drawings), 03 Recent work, In motion jobs, 04 Who we are
  (founder card, facts, team text, then the Sharpline promise). The old
  "Measure twice. Cut once." section was removed (it repeated the steps).
  Nav "How we work" and the hero button point to `#prices`.
- New photos 2026-11-23 (`raw/new3/`, suburbs given by the owner): floor-03
  Pinelands; floor-04/05 + video `bantry-herringbone.mp4` Bantry Bay (new
  suburb page); floor-06..09 Mowbray (before/after); floor-10 + outdoor-07
  Rondebosch; outdoor-05/06 Camps Bay. Area pages show up to 9 real photos.
- New photos 2026-12-23 (suburbs given by the owner): doors-23/24 Khayelitsha
  (doors-24 cropped to hide the neighbour's house number); tv-06/07 Gugulethu
  (new suburb page, 49 areas in total).
- NOT used yet: three professional-looking Bantry Bay shots
  (`raw/new3/*PRO-PHOTO*`). Ask the owner whether we have the photographer's
  permission; if yes, caption them as the floor only.
- Waiting on files from the owner (to be saved in `raw/new3/`):
  1. More team photos (two men in a roof, measuring) → extra carousel slides.
  2. Floor framing over insulation, office partition wall, white/pine tables
     and benches, Durban 2021 pool project tray.
  3. Charles's Google Drive videos (`VID_2025…`) from the email.
- Photos pasted into chat while Claude is mid-turn are NOT saved to disk;
  ask the owner to save files into `raw/` instead.
