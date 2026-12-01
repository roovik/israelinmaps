# Builds /hebrew/idioms/book/: landing page, 8 chapter pages (lettered mosaic = contents) and 48 idiom pages.
# Executed by tools/hebrew.py (shares page, wr, E, ROOT). Data: tools/idiom_book.json.
IB = json.load(open(os.path.join(ROOT, 'tools', 'idiom_book.json'), encoding='utf-8'))
IBU = '/hebrew/idioms/book/'
def ibmd(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'(^|[\s(>])"(?=\S)', lambda m: m.group(1) + '“', s).replace('"', '”').replace("'", '’')
    return re.sub(r'\*(.+?)\*', r'<i>\1</i>', s)
IBCSS = """<style>
.ib{max-width:640px;margin:0 auto;--n:#0a2566;--g:#f8ba2f}
.ib h1{color:var(--fg)!important;opacity:1!important}
.ib .crumb{font-size:14px;margin:0 0 10px}
.ib .mos{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:14px 0}
.ib .mos a{display:block;line-height:0;border-radius:6px;overflow:hidden}
.ib .mos img{width:100%;height:auto;display:block}
.ib .chl{display:block;padding:14px 16px;margin:10px 0;border-radius:12px;border:3px solid var(--g);background:var(--n);color:#fff!important;text-decoration:none}
.ib .chl small{display:block;letter-spacing:.14em;text-transform:uppercase;opacity:.8;font-size:12px}
.ib .chl b{font-size:21px}
.ib .row{display:flex;gap:12px;align-items:center;padding:10px 0;border-top:1px solid rgba(128,128,128,.3);text-decoration:none;color:inherit}
.ib .row img{width:84px;height:84px;object-fit:cover;border-radius:8px;flex:none}
.ib .row .he{color:#b8860b;font-size:24px;font-weight:700;direction:rtl;display:block}
.ib .row i{display:block;font-style:normal;font-weight:700}
.ib .card{background:var(--n);border:3px solid var(--g);border-radius:14px;padding:16px;text-align:center;margin:10px 0}
.ib .card .he{color:#ffc700;font-size:38px;font-weight:700;direction:rtl;line-height:1.2}
.ib .card .tr{color:#fff;font-weight:700;font-size:18px;margin-top:4px}
.ib .pic{width:100%;height:auto;border-radius:10px;display:block;margin:12px 0}
.ib .lb{font-size:12px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:#7a6200}
.ib .lit,.ib .pl{margin:6px 0}
.ib .pl{font-size:19px}
.ib .nav2{display:flex;justify-content:space-between;gap:10px;margin:22px 0;font-size:15px}
</style>"""
def ibpage(title, desc, path, body):
    return page(title, desc, 'https://israelnowlej.com' + path, '<div class="hubslide ib">' + body + '</div>', IBCSS).replace('<body class="newspg">', '<body class="newspg hubpg">', 1)
def tile(c, it, L=True):
    return f'<a href="{IBU}{c["slug"]}/{it["slug"]}/"><img src="{IBU}img/{it["img"]}-L.jpg" alt="{E(it["tr"])}" loading="lazy" width="400" height="400"></a>' if it['img'] else ''
def ib_build():
    n = 0
    for ci, c in enumerate(IB):
        items = c['items']
        has = all(i['img'] for i in items)
        mos = f'<div class="mos">{"".join(tile(c, i) for i in items)}</div>' if has else ''
        rows = ''.join(f'<a class="row" href="{IBU}{c["slug"]}/{i["slug"]}/">' + (f'<img src="{IBU}img/{i["img"]}-t.jpg" alt="" loading="lazy" width="84" height="84">' if i['img'] else '') + f'<span><span class="he" lang="he" dir="rtl">{i["he"]}</span><i>{E(i["tr"])}</i>{ibmd(i["plain"])}</span></a>' for i in items)
        body = f'<p class="crumb"><a href="{IBU}">Israeli Idioms</a></p><h1>Chapter {c["n"]}: {E(c["title"])}</h1>{mos}{rows}'
        pv = IB[ci - 1] if ci else None; nx = IB[ci + 1] if ci < len(IB) - 1 else None
        body += '<div class="nav2"><span>' + (f'<a href="{IBU}{pv["slug"]}/">&#8249; {E(pv["title"])}</a>' if pv else '') + '</span><span>' + (f'<a href="{IBU}{nx["slug"]}/">{E(nx["title"])} &#8250;</a>' if nx else '') + '</span></div>'
        wr(f'hebrew/idioms/book/{c["slug"]}/index.html', ibpage(f'Hebrew Idioms, Chapter {c["n"]}: {c["title"]}', f'Six Hebrew idioms about {c["title"].lower()}, with literal meaning, plain meaning, origin and related expressions.', f'{IBU}{c["slug"]}/', body)); n += 1
        for k, i in enumerate(items):
            pic = f'<img class="pic" src="{IBU}img/{i["img"]}.jpg" alt="{E(i["tr"])}" width="800" height="800">' if i['img'] else ''
            body = (f'<p class="crumb"><a href="{IBU}">Israeli Idioms</a> &#8250; <a href="{IBU}{c["slug"]}/">Chapter {c["n"]}: {E(c["title"])}</a></p>'
                    f'<div class="card"><div class="he" lang="he" dir="rtl">{i["he"]}</div><div class="tr">{E(i["tr"])}</div></div>{pic}'
                    f'<p class="lit"><span class="lb">Literally</span>&nbsp; {ibmd(i["lit"])}</p><p class="pl"><span class="lb">In plain English</span>&nbsp; {ibmd(i["plain"])}</p>'
                    f'<p>{ibmd(i["origin"])}</p><p>{ibmd(i["related"])}</p>')
            pv = items[k - 1] if k else None; nx = items[k + 1] if k < len(items) - 1 else None
            body += '<div class="nav2"><span>' + (f'<a href="{IBU}{c["slug"]}/{pv["slug"]}/">&#8249; {E(pv["tr"])}</a>' if pv else '') + '</span><span>' + (f'<a href="{IBU}{c["slug"]}/{nx["slug"]}/">{E(nx["tr"])} &#8250;</a>' if nx else '') + '</span></div>'
            wr(f'hebrew/idioms/book/{c["slug"]}/{i["slug"]}/index.html', ibpage(f'{i["tr"]}: Hebrew idiom meaning', f'{i["he"]} ({i["tr"]}). Literally: {i["lit"]} In plain English: {i["plain"]}', f'{IBU}{c["slug"]}/{i["slug"]}/', body)); n += 1
    ch = ''.join(f'<a class="chl" href="{IBU}{c["slug"]}/"><small>Chapter {c["n"]}</small><b>{E(c["title"])}</b></a>' for c in IB)
    body = ('<h1>Israeli Idioms</h1><p class="lead">Forty-eight everyday Hebrew idioms in eight chapters. Each one has the Hebrew, a transliteration, the literal meaning, a plain meaning, the story behind it and related expressions.</p>' + ch)
    desc = 'Forty-eight everyday Hebrew idioms with transliteration, literal and plain meanings, origins and related expressions.'
    wr('hebrew/idioms/book/index.html', ibpage('Israeli Idioms: Hebrew idioms explained', desc, IBU, body))
    wr('hebrew/idioms/index.html', ibpage('Hebrew Idioms', desc, '/hebrew/idioms/', f'<h1>Hebrew Idioms</h1><p class="lead">{desc}</p><a class="chl" href="{IBU}"><small>Start here</small><b>Israeli Idioms</b></a>'))
    M = rd('sitemap.xml'); add = ''
    urls = ['/hebrew/idioms/', IBU] + [f'{IBU}{c["slug"]}/' for c in IB] + [f'{IBU}{c["slug"]}/{i["slug"]}/' for c in IB for i in c['items']]
    add = ''.join(f'<url><loc>https://israelnowlej.com{u}</loc></url>\n' for u in urls if f'<loc>https://israelnowlej.com{u}</loc>' not in M)
    if add: wr('sitemap.xml', M.replace('</urlset>', add + '</urlset>'))
    print('idiom book pages', n + 2)
ib_build()
