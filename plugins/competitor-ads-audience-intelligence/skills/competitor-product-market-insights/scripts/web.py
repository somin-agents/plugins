#!/usr/bin/env python3
"""Website channel: competitor (and focal-brand) websites analysed as one more channel, with the same concept tags as posts and ads.

Run after encode.py + build_page.py (step 11), from the run directory. Needs spec.website (references/spec.md).

  python3 web.py brief      writes web/lists.json (the allowed tag values, from site/data/meta.json) and one brief per
                            vendor group in briefs/web_<n>.md (template: references/website-brief.md). Launch one agent per brief.
  python3 web.py build      merges web/out_*.json into site/data/w.json (rows), site/data/x_<MK>_WEB.json (text shards)
                            and site/data/sites.json (vendor profiles: promise, AI claims, pricing, CTA, proof, capabilities).
  python3 web.py snap       screenshots every page into site/w/<hash>.jpg (1280x800 above the fold, JPEG), drops block and
                            error pages, and links previews into w.json and sites.json. Needs Playwright + Chromium.
  python3 web.py mentions   scans post and ad text for named competitors, partners and industry bodies -> site/data/mn.json
                            (the "Companies named in content" heatmap). Independent of the website channel.
  python3 web.py check      prints coverage: items per vendor, pages vs updates, previews, unmapped vendors, unknown tags.

Website items are content items: pid = the vendor's page (spec.website.home_market first, else its only market page),
plat "Website", no engagement metric (m = 0, never counted as organic), pages sit on the last day of the window
(snapshot, r.snap), product updates on their release date. The page shows the Website tick box only when w.json exists;
it is off by default.
"""
import json, os, sys, re, glob, hashlib, datetime as dt, collections as C
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cfg import RUN, SKILL, spec, BRAND, MARKETS, VKEYS, W_END, EPOCH, OFFER_RX, PF_RX

SITE = RUN + 'site/'
WEB = spec.get('website') or {}
CTA_ALLOWED = ["Learn more", "Sign up", "Contact us", "See details", "Download", "Book now", "Apply now", "Get offer",
               "Shop now", "Watch more", "Visit Site", "No button"]

def meta(): return json.load(open(SITE + 'data/meta.json'))

def brief():
    if not WEB.get('vendors'): sys.exit('spec.website.vendors is empty: list the vendors and their domains first (references/spec.md)')
    m = meta(); L = m['lists']
    lists = {"need": L['need'], "incentive_types": L['pt'], "offer_families": m['offers'], "product_families": m['pf'],
             "content_types": L['ct'][:60], "audiences": L['aud'][:60], "cta": CTA_ALLOWED, "verticals": VKEYS}
    os.makedirs(RUN + 'web', exist_ok=True); os.makedirs(RUN + 'briefs', exist_ok=True)
    json.dump(lists, open(RUN + 'web/lists.json', 'w'), indent=1, ensure_ascii=False)
    tpl = open(SKILL + 'references/website-brief.md').read()
    vs = WEB['vendors']; n = int(WEB.get('vendors_per_agent', 8))
    for g in range(0, len(vs), n):
        k = g // n + 1
        b = (tpl.replace('__LISTS__', RUN + 'web/lists.json').replace('__OUT__', RUN + f'web/out_{k}.json')
             .replace('__READ__', WEB.get('read_date') or dt.date.today().isoformat())
             .replace('__SINCE__', WEB.get('updates_since') or (dt.date.fromisoformat(W_END) - dt.timedelta(days=90)).isoformat())
             .replace('__VENDORS__', json.dumps(vs[g:g + n], indent=1, ensure_ascii=False)))
        open(RUN + f'briefs/web_{k}.md', 'w').write(b)
        print(f'briefs/web_{k}.md', [v['name'] for v in vs[g:g + n]])
    print('Launch one general-purpose agent per brief: "Read <brief path> and follow it exactly."')

def day(s):
    if not s: return None
    s = str(s).strip()
    if re.fullmatch(r'\d{4}-\d{2}', s): s += '-15'
    try: return (dt.date.fromisoformat(s[:10]) - EPOCH).days
    except ValueError: return None

def build():
    m = meta(); L = m['lists']; P = m['prof']; cfg = m['cfg']
    ix = lambda lst: {s: i for i, s in reversed(list(enumerate(lst)))}
    NI, PI, CI, AI = ix(L['need']), ix(L['pt']), ix(L['ct']), ix(L['aud'])
    OFI, PFI = ix(m['offers']), ix(m['pf'])
    byname = C.defaultdict(list)
    for p in P.values(): byname[p['name']].append(p)
    vmap = {v['name']: v for v in WEB.get('vendors', [])}
    home = WEB.get('home_market')
    def prof(vendor):
        v = vmap.get(vendor, {}); ps = byname.get(v.get('profile') or vendor, [])
        if not ps: return None
        h = [p for p in ps if p['mk'] == home]
        return (h or ps)[0]
    end = cfg['w_recent'][1]
    rows, tx, sites, miss, unm, n = [], C.defaultdict(dict), [], C.Counter(), set(), 0
    for f in sorted(glob.glob(RUN + 'web/out_*.json')):
        d = json.load(open(f))
        for v in d.get('vendors', []):
            p = prof(v['vendor']); v['profile_name'] = p['name'] if p else None; sites.append(v)
        for it in d.get('items', []):
            p = prof(it['vendor'])
            if not p: unm.add(it['vendor']); continue
            dd = day(it.get('date')) if it.get('kind') == 'update' else None
            snap = dd is None
            if snap or dd > end: dd = end
            def idx(names, I, tag):
                out = []
                for x in names or []:
                    if x in I: out.append(I[x])
                    else: miss[f'{tag}: {x}'] += 1
                return out
            perks = [x for x in it.get('offers', []) if x]; prods = [x for x in it.get('products', []) if x]
            ptn = [x for x in it.get('incentive_types', []) if x in PI]
            of = sum(1 << OFI[x] for x in it.get('offer_families', []) if x in OFI)
            pf = sum(1 << PFI[x] for x in it.get('product_families', []) if x in PFI)
            s_of = ' | '.join(perks); s_pf = ' | '.join(prods + ptn)       # same regex rules as posts (cfg.offers / cfg.prodfam)
            for i, (_, rx) in enumerate(OFFER_RX):
                if rx.search(s_of): of |= 1 << i
            for i, (_, rx) in enumerate(PF_RX):
                if rx.search(s_pf): pf |= 1 << i
            n += 1; rid = 900000000000000 + n
            vert = it.get('vertical') if it.get('vertical') in VKEYS else (vmap.get(it['vendor'], {}).get('vertical') or 'o')
            rows.append({"id": rid, "pid": p['pid'], "mk": p['mk'], "snap": snap, "url": it.get('url'), "d": dd, "v": vert,
                         "fu": {"TOFU": 0, "MOFU": 1, "BOFU": 2}.get(it.get('funnel'), 0), "of": of, "pf": pf,
                         "gs": {"goods": 1, "services": 2, "both": 3}.get(it.get('gs'), 0), "nc": {"B2C": 1, "B2B": 2, "both": 3}.get(it.get('nc'), 0),
                         "pt": idx(it.get('incentive_types'), PI, 'incentive'), "need": idx(it.get('need'), NI, 'need'),
                         "ct": idx(it.get('content_types'), CI, 'content type'), "aud": idx(it.get('audiences'), AI, 'audience'),
                         "cta": it.get('cta') or "", "la": 1 if it.get('launch') else 0, "perk": perks, "prod": prods})
            tx[p['mk']][str(rid)] = [(it.get('text') or '')[:260], (it.get('title') or '')[:110], ""]
    read = WEB.get('read_date') or dt.date.today().isoformat()
    rl = dt.date.fromisoformat(read); read_label = f'{rl.day} {rl.strftime("%b %Y")}'
    scope = ["Website channel", f"{len(rows)} items from {len({r['pid'] for r in rows})} websites, read {read_label}: one item per page "
             "(homepage, product, pricing, security) plus one per dated product update from release notes and news. Each is tagged with the "
             "same concept categories as posts and ads (product family, offer type, incentive type, customer need, content type, audience, "
             "offering, segment, funnel, product and offer names). Pages are a snapshot placed on the last day of the window; updates sit on "
             "their release date. Items sit under each vendor's " + (f"{home} page (or its only market page)" if home else "first market page") +
             ". Websites have no engagement metric, so they never count toward interactions. Off by default: tick Website in the channel filter."]
    json.dump({"rows": rows, "scope": scope, "read": f'{rl.day} {rl.strftime("%b")}'}, open(SITE + 'data/w.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    for f in glob.glob(SITE + 'data/x_*_WEB.json'): os.remove(f)
    for mk, t in tx.items(): json.dump(t, open(SITE + f'data/x_{mk}_WEB.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump({"checked": read_label, "vendors": sites}, open(SITE + 'data/sites.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'website items;', sum(r['snap'] for r in rows), 'pages,', sum(not r['snap'] for r in rows), 'updates;', len(sites), 'vendor profiles')
    if unm: print('NOT MAPPED to a SOMIN page (fix spec.website.vendors[].profile):', sorted(unm))
    if miss: print('tag values not in the lists (dropped):', miss.most_common(12))

BAD = ['403 error', 'been blocked', 'access denied', 'request could not be satisfied', 'page not found', '404', 'attention required',
       'just a moment', 'verify you are human', 'internal server error']
HIDE = ("#onetrust-consent-sdk,#onetrust-banner-sdk,#CybotCookiebotDialog,.cky-consent-container,#usercentrics-root,#hs-eu-cookie-confirmation,"
        ".cookie-banner,#cookie-banner,[id*='cookie-consent'],[class*='cookie-consent'],[id*='CookieConsent'],#truste-consent-track,"
        ".osano-cm-window,#didomi-host,.cc-window,#qc-cmp2-container{display:none!important}")

def snap():
    import asyncio
    from playwright.async_api import async_playwright
    w = json.load(open(SITE + 'data/w.json')); s = json.load(open(SITE + 'data/sites.json'))
    urls = sorted({r['url'] for r in w['rows'] if r.get('url')} | {u for v in s['vendors'] for u in v.get('pages', [])})
    os.makedirs(SITE + 'w', exist_ok=True); ok = {}
    async def one(br, u, sem):
        async with sem:
            h = hashlib.md5(u.encode()).hexdigest()[:12]; path = SITE + f'w/{h}.jpg'
            ctx = await br.new_context(viewport={'width': 1280, 'height': 800}, ignore_https_errors=True, locale='en-US')
            pg = await ctx.new_page()
            try:
                await pg.goto(u, timeout=30000, wait_until='domcontentloaded'); await pg.wait_for_timeout(3500)
                body = (await pg.inner_text('body'))[:600].lower(); title = (await pg.title()).lower()
                if any(b in title or b in body for b in BAD) or len(body.strip()) < 80: print('blocked or error page:', u)
                else:
                    await pg.add_style_tag(content=HIDE); await pg.wait_for_timeout(300)
                    await pg.screenshot(path=path, type='jpeg', quality=62, clip={'x': 0, 'y': 0, 'width': 1280, 'height': 800}); ok[u] = h
            except Exception as e: print('failed:', u, str(e)[:70])
            await ctx.close()
    async def main():
        async with async_playwright() as p:
            px = os.environ.get('HTTPS_PROXY')
            br = await p.chromium.launch(proxy={'server': px} if px else None, args=['--ignore-certificate-errors'])
            sem = asyncio.Semaphore(6); await asyncio.gather(*[one(br, u, sem) for u in urls]); await br.close()
    asyncio.run(main())
    for f in glob.glob(SITE + 'w/*.jpg'):
        if os.path.basename(f)[:-4] not in ok.values(): os.remove(f)
    for r in w['rows']:
        r.pop('pv', None)
        if ok.get(r.get('url')): r['pv'] = ok[r['url']]
    for v in s['vendors']: v['pv'] = [[ok[u], u] for u in v.get('pages', []) if u in ok][:3]
    json.dump(w, open(SITE + 'data/w.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    json.dump(s, open(SITE + 'data/sites.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(urls), 'urls;', len(ok), 'previews;', sum(1 for r in w['rows'] if r.get('pv')), 'of', len(w['rows']), 'items have one')

PARTNERS = [("Microsoft", "partner", r"\bMicrosoft\b|\bCopilot\b|\bAzure\b", 0), ("Google", "partner", r"\bGoogle\b|\bGemini\b", 0),
            ("AWS", "partner", r"\bAWS\b|Amazon Web Services", 0), ("OpenAI / ChatGPT", "partner", r"OpenAI|ChatGPT|\bGPT-?\d", 0),
            ("Anthropic / Claude", "partner", r"Anthropic|\bClaude\b", 0), ("Salesforce", "partner", r"Salesforce", 0),
            ("SAP", "partner", r"\bSAP\b|SuccessFactors", 0), ("Workday", "partner", r"\bWorkday\b", 0), ("NVIDIA", "partner", r"NVIDIA", re.I),
            ("Gartner", "body", r"\bGartner\b", 0), ("Forrester", "body", r"\bForrester\b", 0), ("GDPR", "body", r"\bGDPR\b|\bDSGVO\b", 0),
            ("ISO 27001", "body", r"ISO\s?/?(IEC)?\s?27001", re.I), ("EU AI Act", "body", r"AI Act|KI-Verordnung", 0)]

def mentions():
    m = meta(); P = m['prof']
    ents = spec.get('mention_entities')
    if ents: E = [(l, k, r, re.I if f else 0) for l, k, r, f in ents]
    else:
        skip = set(spec.get('mention_skip', []))   # page names that are also common words ("Class", "Matter")
        names = sorted({p['name'] for p in P.values() if not p.get('regulator') and p['name'] not in skip})
        short = lambda n: re.sub(r'\s*\(.*?\)', '', n).strip()
        # case-sensitive: brand names are capitalised, and this keeps "class" or "zoom in" from matching
        E = [(n, 'brand', r'\b' + re.escape(short(n)) + r'\b', 0) for n in names if len(short(n)) > 3]
        E += [tuple(x) for x in spec.get('mention_extra', [])] + PARTNERS
    CR = [(l, k, re.compile(r, f)) for l, k, r, f in E]
    out, cnt = {}, C.Counter()
    for mk in MARKETS:
        c = json.load(open(SITE + f'data/c_{mk}.json')); pid_of = dict(zip(c['id'], c['pid'])); tx = {}
        for f in glob.glob(SITE + f'data/x_{mk}_*.json'):
            if not f.endswith('_WEB.json'): tx.update(json.load(open(f)))
        for sid, v in tx.items():
            p = P.get(str(pid_of.get(int(sid))))
            if not p or p.get('regulator'): continue
            t = (v[0] or '') + ' ' + (v[1] or '')
            hit = [j for j, (l, k, r) in enumerate(CR) if l != p['name'] and r.search(t)]
            if hit: out[sid] = hit; cnt.update(CR[j][0] for j in hit)
    json.dump({"ents": [[l, k] for l, k, _ in CR], "m": out}, open(SITE + 'data/mn.json', 'w'), separators=(',', ':'))
    print(len(out), 'items name someone; top:', cnt.most_common(12))

def check():
    w = json.load(open(SITE + 'data/w.json')); m = meta(); P = m['prof']
    by = C.Counter((P[str(r['pid'])]['name'], 'page' if r['snap'] else 'update') for r in w['rows'])
    for (n, k), c in sorted(by.items()): print(f'{n:32s} {k:7s} {c}')
    print('previews:', sum(1 for r in w['rows'] if r.get('pv')), 'of', len(w['rows']))

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    {'brief': brief, 'build': build, 'snap': snap, 'mentions': mentions, 'check': check}.get(cmd, lambda: sys.exit(__doc__))()
