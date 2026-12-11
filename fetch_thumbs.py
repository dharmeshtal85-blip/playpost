import json, re, io, os, urllib.request, urllib.parse, ssl
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

UA = {'User-Agent': 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Mobile Safari/537.36',
      'Accept': 'text/html,application/xhtml+xml,image/*,*/*;q=0.8'}
OUT = '/tmp/playpost_thumbs_v2'
os.makedirs(OUT, exist_ok=True)
games = json.load(open(os.path.expanduser('~/workspace/playpost-site/games.json')))

def fetch(url, timeout=20, limit=8_000_000):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(limit), r.geturl(), r.headers.get_content_type()

def meta_image(html, base):
    # find og:image / twitter:image in either attribute order
    pats = [
        r'<meta[^>]+(?:property|name)=["\'](?:og:image(?::secure_url)?|twitter:image(?::src)?)["\'][^>]+content=["\']([^"\']+)["\']',
        r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\'](?:og:image(?::secure_url)?|twitter:image(?::src)?)["\']',
    ]
    cands = []
    for p in pats:
        cands += re.findall(p, html, re.I)
    seen = []
    for c in cands:
        c = c.replace('&amp;', '&').strip()
        u = urllib.parse.urljoin(base, c)
        if u not in seen:
            seen.append(u)
    return seen

def process(slug, data):
    im = Image.open(io.BytesIO(data))
    im.load()
    w, h = im.size
    if w < 400:
        return None, f'too small {w}x{h}'
    im = im.convert('RGB')
    # generic logo on white detection: mostly near-white + low colour variance
    small = im.resize((64, 64))
    px = list(small.getdata())
    near_white = sum(1 for r, g, b in px if r > 242 and g > 242 and b > 242) / len(px)
    if near_white > 0.88:
        return None, f'generic logo on white ({near_white:.0%} white) {w}x{h}'
    target = 1.6
    ar = w / h
    if ar > 1.85 or ar < 1.25:
        # extreme aspect: fit whole image over blurred fill so text/art is not cut
        from PIL import ImageFilter
        bg = im.resize((640, 400)).filter(ImageFilter.GaussianBlur(24))
        fg = im.copy(); fg.thumbnail((640, 400), Image.LANCZOS)
        bg.paste(fg, ((640 - fg.width)//2, (400 - fg.height)//2))
        im = bg
    elif ar > target:
        nw = int(h * target); x = (w - nw) // 2
        im = im.crop((x, 0, x + nw, h)).resize((640, 400), Image.LANCZOS)
    else:
        nh = int(w / target); y = (h - nh) // 2
        im = im.crop((0, y, w, y + nh)).resize((640, 400), Image.LANCZOS)
    path = os.path.join(OUT, slug + '.webp')
    q = 82
    while True:
        im.save(path, 'WEBP', quality=q, method=6)
        if os.path.getsize(path) < 80_000 or q <= 55:
            break
        q -= 9
    return (w, h, os.path.getsize(path), round(near_white, 3)), None

def one(g):
    slug, url = g['slug'], g['url']
    rec = {'slug': slug, 'name': g['name'], 'page': url, 'source': None, 'status': 'fallback', 'reason': None}
    try:
        html_b, final, ct = fetch(url)
        html = html_b.decode('utf-8', 'ignore')
        cands = meta_image(html, final)
        if not cands:
            rec['reason'] = 'no og/twitter image in page'
            return rec
        errors = []
        for cand in cands[:3]:
            try:
                data, ifinal, ict = fetch(cand)
                info, err = process(slug, data)
                if err:
                    errors.append(f'{cand} -> {err}')
                    continue
                rec.update(status='og', source=cand, final_image_url=ifinal,
                           orig_w=info[0], orig_h=info[1], bytes=info[2], white_frac=info[3])
                return rec
            except Exception as e:
                errors.append(f'{cand} -> {type(e).__name__}: {e}')
        rec['reason'] = '; '.join(errors)[:400]
    except Exception as e:
        rec['reason'] = f'page fetch {type(e).__name__}: {e}'
    return rec

with ThreadPoolExecutor(max_workers=8) as ex:
    results = list(ex.map(one, games))

json.dump(results, open(os.path.join(OUT, 'thumbs_manifest.json'), 'w'), indent=1)
og = [r for r in results if r['status'] == 'og']
fb = [r for r in results if r['status'] != 'og']
print(f"OG OK: {len(og)}/61  FALLBACK: {len(fb)}")
print(f"total bytes og thumbs: {sum(r['bytes'] for r in og)} avg {sum(r['bytes'] for r in og)//max(len(og),1)}")
for r in fb:
    print('FALLBACK', r['slug'], '-', r['reason'])
for r in og:
    print('OK', r['slug'], f"{r['orig_w']}x{r['orig_h']}", r['bytes'], r['source'][:110])
