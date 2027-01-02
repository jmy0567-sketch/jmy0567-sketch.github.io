# -*- coding: utf-8 -*-
# 드림애드컴 매체별 사이트 생성기: 대형마트(mart-ad) · 충남 버스·택시·전광판(bus-ad)
# 사용: python _tools/adsites.py   → mart-ad/*.html, bus-ad/*.html, sitemap.xml, robots.txt, llms.txt
# 원칙: 사실만. 가격은 대표님이 확인한 것만(천안·아산 시내버스 1대 월 30만 원부터). 옛 사이트(2024) 가격은 확인 전까지 "견적".
import json, os, html as H
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GH = "https://jmy0567-sketch.github.io/"
TEL, TEL_LINK, MAIL = "1599-3611", "tel:15993611", "ad3611@naver.com"
ADDR = "충남 천안시 서북구 불당34길 3-16"
LASTMOD = "2026-12-25"
ORG_ID = GH + "dreamadcom/#business"

def esc(s): return H.escape(s, quote=True)

def img(site, f, alt, lazy=True, cls=""):
    w, h = Image.open(os.path.join(ROOT, site, "img", f)).size
    return (f'<img src="img/{f}" alt="{esc(alt)}" width="{w}" height="{h}"' + (' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"')
            + (f' class="{cls}"' if cls else '') + '>')

CSS = r"""
:root{--c:#d6262f;--c2:#a81a22;--soft:#fff1f1;--ink:#1a1d24;--ink2:#3b414d;--muted:#6b7280;--line:#e8e8ec;--bg:#ffffff;--bg2:#f6f6f8;--acc:#ffd23f}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;font-family:Pretendard,-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;color:var(--ink);background:var(--bg);line-height:1.65;word-break:keep-all;padding-bottom:70px}
img{max-width:100%;height:auto;display:block}a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 18px}
.top{position:sticky;top:0;z-index:30;background:rgba(255,255,255,.96);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:12px;height:62px}
.brand{display:flex;align-items:center;gap:9px;text-decoration:none;font-weight:800;letter-spacing:-.02em;line-height:1.1;white-space:nowrap}
.brand i{width:34px;height:34px;border-radius:9px;background:var(--c);color:#fff;display:grid;place-items:center;font-style:normal;font-size:18px}
.brand small{display:block;font-size:11.5px;font-weight:600;color:var(--c);letter-spacing:0;margin-top:2px}
.nav{margin-left:auto;display:flex;gap:2px;overflow-x:auto;scrollbar-width:none}.nav::-webkit-scrollbar{display:none}
.nav a{white-space:nowrap;text-decoration:none;font-size:14.5px;font-weight:650;padding:8px 11px;border-radius:9px;color:var(--ink2)}
.nav a:hover,.nav a.on{background:var(--soft);color:var(--c2)}
.tcall{white-space:nowrap;text-decoration:none;font-weight:800;background:var(--c);color:#fff;border-radius:999px;padding:9px 15px;font-size:14.5px}
@media(max-width:760px){.top .wrap{flex-wrap:wrap;height:auto;padding-top:9px;padding-bottom:4px;gap:6px}.nav{order:3;width:100%;margin-left:-6px}.tcall{margin-left:auto;padding:7px 12px;font-size:13.5px}}
.hero{position:relative;color:#fff;background:#111;overflow:hidden}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.85}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,10,14,.78) 0%,rgba(10,10,14,.42) 62%,rgba(10,10,14,.12) 100%)}
@media(max-width:760px){.hero:after{background:linear-gradient(180deg,rgba(10,10,14,.25) 0%,rgba(10,10,14,.7) 45%,rgba(10,10,14,.88) 100%)}.hero .wrap{padding:150px 18px 48px}}
.hero .wrap{position:relative;z-index:1;padding:78px 18px 70px}
.kicker{display:inline-block;font-size:13.5px;font-weight:800;color:var(--acc);letter-spacing:.02em;margin-bottom:12px}
.hero h1{font-size:clamp(30px,5.6vw,54px);line-height:1.18;margin:0 0 16px;letter-spacing:-.035em;max-width:760px}
.hero h1 b{color:var(--acc)}
.hero p.lead{font-size:clamp(16px,2.2vw,19px);max-width:620px;color:#eceef2;margin:0 0 26px}
.btns{display:flex;flex-wrap:wrap;gap:10px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:7px;text-decoration:none;font-weight:800;padding:14px 22px;border-radius:12px;font-size:16px;border:0;cursor:pointer;font-family:inherit}
.btn.main{background:var(--c);color:#fff}.btn.main:hover{background:var(--c2)}
.btn.ghost{background:rgba(255,255,255,.12);color:#fff;border:1.5px solid rgba(255,255,255,.55)}
.btn.dark{background:var(--ink);color:#fff}
.btn.line{border:1.5px solid var(--line);color:var(--ink);background:#fff}
.trust{display:flex;flex-wrap:wrap;gap:8px 18px;margin-top:26px;font-size:14px;color:#d9dce3}
.trust span:before{content:"✓ ";color:var(--acc);font-weight:900}
.chips{display:flex;gap:8px;overflow-x:auto;padding:16px 0;scrollbar-width:none}.chips::-webkit-scrollbar{display:none}
.chips a{white-space:nowrap;text-decoration:none;font-weight:700;font-size:14.5px;padding:9px 15px;border-radius:999px;background:var(--bg2);border:1px solid var(--line)}
.chips a:hover{border-color:var(--c);color:var(--c2)}
.bar{background:#fff;border-bottom:1px solid var(--line);position:sticky;top:62px;z-index:20}
@media(max-width:760px){.bar{top:96px}}
section{padding:68px 0;scroll-margin-top:120px}section.gray{background:var(--bg2)}section.dark{background:var(--ink);color:#fff}
.sh{margin-bottom:28px}.sh .eb{font-size:13.5px;font-weight:800;color:var(--c);letter-spacing:.04em}
.sh h2{font-size:clamp(24px,3.6vw,36px);line-height:1.28;margin:6px 0 10px;letter-spacing:-.03em}
.sh p{margin:0;color:var(--muted);max-width:720px;font-size:16.5px}
section.dark .sh p{color:#c7cad1}section.dark .sh .eb{color:var(--acc)}
.grid{display:grid;gap:16px}.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
@media(max-width:900px){.g3,.g4{grid-template-columns:repeat(2,1fr)}}
@media(max-width:600px){.g2,.g3,.g4{grid-template-columns:1fr}.why{padding:16px 18px}.why b{font-size:20px}}
.card{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;text-decoration:none}
.card img{aspect-ratio:4/3;object-fit:cover;width:100%}
.card .bd{padding:18px 18px 20px;display:flex;flex-direction:column;gap:6px;flex:1}
.card h3{margin:0;font-size:19px;letter-spacing:-.02em}.card p{margin:0;color:var(--muted);font-size:15px}
.card .more{margin-top:auto;align-self:flex-start;margin-top:10px;font-weight:800;color:var(--c2);background:var(--soft);font-size:15px;padding:9px 14px;border-radius:10px}
a.card:hover{border-color:var(--c);box-shadow:0 8px 24px rgba(0,0,0,.06)}
.why{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px}
.why b{display:block;font-size:24px;color:var(--c);letter-spacing:-.02em;line-height:1.2;margin-bottom:6px}
.why span{color:var(--ink2);font-size:15px}
.media{display:grid;grid-template-columns:1.05fr 1fr;gap:30px;align-items:start;padding:30px 0;border-top:1px solid var(--line);scroll-margin-top:120px}
.media:first-of-type{border-top:0}
@media(max-width:820px){.media{grid-template-columns:1fr;gap:16px}}
.media .ph{display:grid;gap:8px}.media .ph img{border-radius:14px;width:100%;aspect-ratio:4/3;object-fit:cover}
.media .ph .two{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.media h3{font-size:23px;margin:0 0 6px;letter-spacing:-.02em}.media h3 small{font-size:13px;font-weight:800;color:var(--c);background:var(--soft);padding:3px 8px;border-radius:6px;margin-left:6px;vertical-align:3px}
.media p.d{margin:0 0 14px;color:var(--ink2)}
table.spec{width:100%;border-collapse:collapse;font-size:15px;background:#fff;border-radius:12px;overflow:hidden;border:1px solid var(--line)}
table.spec th,table.spec td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
table.spec th{width:32%;background:var(--bg2);font-weight:700;color:var(--ink2);white-space:nowrap}
@media(max-width:520px){table.spec th{white-space:normal;width:30%}table.spec{font-size:14.5px}}
table.spec tr:last-child th,table.spec tr:last-child td{border-bottom:0}
.price{color:var(--c2);font-weight:800}
.note{font-size:13.5px;color:var(--muted);margin-top:10px}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(5,1fr);gap:12px;list-style:none;padding:0;margin:0}
@media(max-width:900px){.steps{grid-template-columns:1fr 1fr}}@media(max-width:520px){.steps{grid-template-columns:1fr}}
.steps li{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:16px;padding:18px}
.steps li:before{counter-increment:s;content:counter(s,decimal-leading-zero);display:block;font-weight:900;color:var(--acc);font-size:20px;margin-bottom:6px}
.steps b{display:block;font-size:17px;margin-bottom:4px}.steps span{font-size:14.5px;color:#c9ccd3}
.case{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px;text-decoration:none;display:block}
.case .t{font-size:13px;font-weight:800;color:var(--c)}.case h3{margin:4px 0 6px;font-size:17.5px}.case p{margin:0;color:var(--muted);font-size:14.5px}
a.case:hover{border-color:var(--c)}
.regions{display:flex;flex-wrap:wrap;gap:8px}
.regions a,.regions span{text-decoration:none;font-weight:700;padding:10px 16px;border-radius:12px;background:#fff;border:1.5px solid var(--line);font-size:15.5px;cursor:pointer}
.regions a:hover,.regions .sel{border-color:var(--c);color:var(--c2);background:var(--soft)}
.faq details{background:#fff;border:1px solid var(--line);border-radius:14px;margin-bottom:10px}
.faq summary{cursor:pointer;padding:17px 46px 17px 18px;font-weight:750;font-size:16.5px;list-style:none;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";position:absolute;right:18px;top:12px;font-size:24px;color:var(--c);font-weight:600}
.faq details[open] summary:after{content:"−"}
.faq .a{padding:0 18px 18px;color:var(--ink2)}
.quote{background:#fff;color:var(--ink);border-radius:20px;padding:24px;display:grid;gap:12px;max-width:620px}
.quote label{font-weight:700;font-size:14.5px;display:grid;gap:6px}
.quote select,.quote input{font:inherit;font-size:16px;padding:12px;border:1.5px solid var(--line);border-radius:11px;background:#fff;width:100%}
.quote .row{display:grid;grid-template-columns:1fr 1fr;gap:10px}@media(max-width:520px){.quote .row{grid-template-columns:1fr}}
.quote small{color:var(--muted);font-size:13px}
.crumb{font-size:13.5px;color:var(--muted);padding:14px 0 0}.crumb a{text-decoration:none}.crumb a:hover{color:var(--c)}
.page-hero{padding:34px 18px 26px;border-bottom:1px solid var(--line)}
.page-hero h1{font-size:clamp(28px,4.6vw,44px);line-height:1.2;margin:8px 0 12px;letter-spacing:-.035em}
.page-hero p{margin:0;color:var(--ink2);max-width:760px;font-size:17px}
.sub-links{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
footer{background:#0f1115;color:#aeb3bd;padding:46px 0 30px;font-size:14.5px}
footer .wrap{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:26px}@media(max-width:760px){footer .wrap{grid-template-columns:1fr}}
footer h4{color:#fff;margin:0 0 10px;font-size:15px}footer ul{list-style:none;padding:0;margin:0;display:grid;gap:7px}footer a{text-decoration:none}footer a:hover{color:#fff}
footer .copy{grid-column:1/-1;border-top:1px solid #262a32;padding-top:18px;font-size:13px;color:#7f8590}
.fixbar{position:fixed;left:0;right:0;bottom:0;z-index:40;display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:8px 10px calc(8px + env(safe-area-inset-bottom));background:rgba(255,255,255,.97);border-top:1px solid var(--line)}
.fixbar a{display:flex;align-items:center;justify-content:center;gap:6px;text-decoration:none;font-weight:800;border-radius:12px;padding:13px 8px;font-size:16px}
.fixbar .t{background:var(--c);color:#fff}.fixbar .s{background:var(--ink);color:#fff}
@media(min-width:900px){.fixbar{left:auto;right:18px;bottom:18px;width:360px;border:1px solid var(--line);border-radius:16px;box-shadow:0 10px 30px rgba(0,0,0,.12)}body{padding-bottom:0}}
.tag{display:inline-block;font-size:12.5px;font-weight:800;color:var(--c2);background:var(--soft);padding:3px 9px;border-radius:6px}
"""

QUOTE_JS = r"""<script>(function(){var f=document.getElementById('qf');if(!f)return;f.addEventListener('submit',function(e){e.preventDefault();var L=[],els=f.querySelectorAll('[data-k]');for(var i=0;i<els.length;i++){var v=(els[i].value||'').trim();if(v)L.push(els[i].getAttribute('data-k')+': '+v)}var b='['+f.getAttribute('data-title')+']\n'+L.join('\n');location.href='sms:15993611?&body='+encodeURIComponent(b)});var pre=document.querySelectorAll('[data-pick]');for(var j=0;j<pre.length;j++){pre[j].addEventListener('click',function(){var k=this.getAttribute('data-pick'),v=this.getAttribute('data-val'),t=f.querySelector('[data-k="'+k+'"]');if(t){if(t.tagName==='SELECT'){var ok=false;for(var o=0;o<t.options.length;o++){if(t.options[o].value===v)ok=true}if(!ok){var op=document.createElement('option');op.value=v;op.textContent=v;t.appendChild(op)}}t.value=v;var s=this.parentNode.querySelectorAll('.sel');for(var x=0;x<s.length;x++)s[x].classList.remove('sel');this.classList.add('sel')}})}})();</script>"""

def analytics(site, nad, cat):
    return ('<script src="//wcs.naver.net/wcslog.js"></script>\n'
      '<script>if(!wcs_add)var wcs_add={};var NAD_KEY="' + nad + '",NA_KEY="88f1dc14c3c978";if(window.wcs){wcs_add["wa"]=NAD_KEY;wcs.inflow("jmy0567-sketch.github.io/' + site + '");wcs_do();wcs_add["wa"]=NA_KEY;wcs_do();}'
      'function nadLead(k){var t={tel:"custom001",sms:"custom002",smsform:"lead"}[k];if(!t||!window.wcs||typeof wcs.trans!=="function")return;var p=wcs_add["wa"];try{wcs_add["wa"]=NAD_KEY;wcs.trans({type:t})}catch(e){}finally{wcs_add["wa"]=p}}'
      '(function(){var C="' + cat + '";function nt(k){try{if(window.wcs&&typeof wcs.event==="function")wcs.event(C,k)}catch(e){}nadLead(k)}document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;var h=a.getAttribute("href")||"";var k=/^tel:/i.test(h)?"tel":/^sms:/i.test(h)?"sms":"";if(k)nt(k)},true);document.addEventListener("submit",function(e){if(e.target.id==="qf")nt("smsform")},true)})();</script>')

def org_ld():
    return {"@type": ["Organization", "LocalBusiness"], "@id": ORG_ID, "name": "주식회사 드림애드컴", "alternateName": "드림애드컴",
            "telephone": "+82-1599-3611", "email": MAIL, "url": GH + "dreamadcom/",
            "address": {"@type": "PostalAddress", "streetAddress": "불당34길 3-16", "addressLocality": "천안시 서북구", "addressRegion": "충청남도", "addressCountry": "KR"},
            "sameAs": ["https://blog.naver.com/dreamadcom_"]}

def page(site, cfg, fn, title, desc, body, crumbs, extra_ld=None, faq=None, og_img=None):
    url = GH + site + "/" + ("" if fn == "index.html" else fn)
    graph = [org_ld(),
             {"@type": "WebSite", "@id": GH + site + "/#website", "url": GH + site + "/", "name": cfg["site_name"], "inLanguage": "ko-KR", "publisher": {"@id": ORG_ID}},
             {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "ko-KR", "isPartOf": {"@id": GH + site + "/#website"}, "about": {"@id": ORG_ID}, "dateModified": LASTMOD}]
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": cfg["site_name"], "item": GH + site + "/"}]
        for i, (n, u) in enumerate(crumbs, 2): items.append({"@type": "ListItem", "position": i, "name": n, "item": GH + site + "/" + u})
        graph.append({"@type": "BreadcrumbList", "itemListElement": items})
    if faq:
        graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    if extra_ld: graph += extra_ld
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    og = GH + site + "/img/" + (og_img or cfg["og"])
    nav = "".join(f'<a href="{u}"' + (' class="on"' if u == fn or (u == "./" and fn == "index.html") else '') + f'>{n}</a>' for n, u in cfg["nav"])
    cr = ""
    if crumbs:
        cr = '<div class="wrap crumb"><a href="./">' + esc(cfg["site_name"]) + '</a>' + "".join(f' / <a href="{u}">{esc(n)}</a>' for n, u in crumbs) + '</div>'
    other = " · ".join(f'<a href="{u}">{n}</a>' for n, u in cfg["others"])
    links = "".join(f'<li><a href="{u}">{n}</a></li>' for n, u in cfg["nav"] if not u.startswith("http"))
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="{cfg['color']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(cfg['site_name'])}">
<meta property="og:locale" content="ko_KR">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23{cfg['color'][1:]}'/%3E%3Ctext x='32' y='45' font-size='38' font-weight='900' text-anchor='middle' font-family='Arial' fill='%23fff'%3E{cfg['mark']}%3C/text%3E%3C/svg%3E">
<style>{cfg['css']}</style>
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="./"><i>{cfg['mark']}</i><span>드림애드컴<small>{esc(cfg['tag'])}</small></span></a>
<nav class="nav" aria-label="주 메뉴">{nav}</nav>
<a class="tcall" href="{TEL_LINK}">☎ {TEL}</a>
</div></header>
{cr}
<main>
{body}
</main>
<footer><div class="wrap">
<div><h4>(주)드림애드컴 · {esc(cfg['tag'])}</h4><p style="margin:0">{cfg['about']}</p></div>
<div><h4>상담</h4><ul><li>대표전화 <a href="{TEL_LINK}" style="color:#fff;font-weight:800">{TEL}</a></li><li>이메일 <a href="mailto:{MAIL}">{MAIL}</a></li><li>평일 10:00~18:00</li><li>본사 {ADDR}</li><li><a href="https://blog.naver.com/dreamadcom_" rel="noopener" target="_blank">네이버 블로그</a></li></ul></div>
<div><h4>안내</h4><ul>{links}</ul></div>
<p class="copy">드림애드컴의 다른 광고: {other}<br>© 2026 (주)드림애드컴 DreamAdcom</p>
</div></footer>
<div class="fixbar"><a class="t" href="{TEL_LINK}">☎ 전화 상담</a><a class="s" href="#quote">✉ 문자 상담</a></div>
{QUOTE_JS}
{analytics(site, cfg['nad'], cfg['cat'])}
</body>
</html>
"""

def quote_block(site, title, fields, heading, sub):
    rows = []
    for f in fields:
        k, kind = f[0], f[1]
        if kind == "select":
            opts = "".join(f'<option value="{esc(o)}">{esc(o)}</option>' for o in [""] + f[2])
            rows.append(f'<label>{k}<select data-k="{k}" aria-label="{k}">{opts}</select></label>')
        else:
            rows.append(f'<label>{k}<input data-k="{k}" placeholder="{esc(f[2])}" aria-label="{k}"></label>')
    pair = []
    for i in range(0, len(rows), 2): pair.append('<div class="row">' + "".join(rows[i:i+2]) + '</div>')
    return f"""<section class="dark" id="quote"><div class="wrap">
<div class="sh"><span class="eb">FREE QUOTE</span><h2>{heading}</h2><p>{sub}</p></div>
<form class="quote" id="qf" data-title="{esc(title)}">
{''.join(pair)}
<button class="btn main" type="submit">상담 요청 문자 작성</button>
<a class="btn line" href="{TEL_LINK}">바로 전화하기 {TEL}</a>
<small>누르면 휴대폰 문자 창이 열리고 위 내용이 채워집니다. 보내 주시면 담당자가 확인해 연락드립니다. 이 화면은 내용을 저장하지 않습니다. 문자 창이 열리지 않으면 전화나 이메일 {MAIL}로 보내 주세요.</small>
</form></div></section>"""

def faq_block(faq):
    return '<section class="gray" id="faq"><div class="wrap"><div class="sh"><span class="eb">FAQ</span><h2>자주 묻는 질문</h2></div><div class="faq">' + "".join(
        f'<details><summary>{esc(q)}</summary><div class="a">{esc(a)}</div></details>' for q, a in faq) + '</div></div></section>'

def steps_block(steps, heading="이렇게 진행합니다", sub=""):
    return f'<section class="dark"><div class="wrap"><div class="sh"><span class="eb">PROCESS</span><h2>{heading}</h2><p>{sub}</p></div><ol class="steps">' + "".join(
        f'<li><b>{a}</b><span>{b}</span></li>' for a, b in steps) + '</ol></div></section>'

def spec_table(rows):
    return '<table class="spec">' + "".join(f'<tr><th>{a}</th><td>{b}</td></tr>' for a, b in rows) + '</table>'

def media_block(site, mid, name, badge, desc, photos, rows, note=""):
    ph = img(site, photos[0][0], photos[0][1])
    if len(photos) > 1:
        ph += '<div class="two">' + "".join(img(site, f, a) for f, a in photos[1:3]) + '</div>'
    b = f'<small>{badge}</small>' if badge else ''
    return f"""<div class="media" id="{mid}"><div class="ph">{ph}</div><div>
<h3>{name}{b}</h3><p class="d">{desc}</p>{spec_table(rows)}{f'<p class="note">{note}</p>' if note else ''}
<div class="btns" style="margin-top:14px"><a class="btn main" href="#quote" data-pick="광고 매체" data-val="{esc(name)}">이 매체로 상담</a></div></div></div>"""

def write(site, fn, s):
    open(os.path.join(ROOT, site, fn), "w", encoding="utf-8", newline="\n").write(s)

def seo_files(site, cfg, pages, llms):
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f'  <url><loc>{GH}{site}/{"" if p == "index.html" else p}</loc><lastmod>{LASTMOD}</lastmod></url>\n' for p in pages) + '</urlset>\n'
    write(site, "sitemap.xml", sm)
    write(site, "llms.txt", llms)

# ─────────────────────────── 대형마트 ───────────────────────────
MART = dict(site_name="드림애드컴 대형마트 광고", tag="전국 대형마트 광고", mark="M", color="#d6262f", nad="s_3b47da5ab269", cat="Mart", og="movingwalk-wrap.jpg",
    css=CSS,
    nav=[("홈", "./"), ("이마트", "emart.html"), ("홈플러스", "homeplus.html"), ("롯데마트", "lotte.html"), ("진행 사례", "./#cases"), ("견적 문의", "#quote")],
    about="전국 이마트 · 홈플러스 · 롯데마트 매장 광고 대행<br>쇼핑카트 · 무빙워크 · 와이드칼라 · 매장 영상(LIVE TV) · 주차장 광고",
    others=[("LED 홍보차", GH + "dreamadcom/"), ("충남 버스·택시·전광판", GH + "bus-ad/"), ("택배차 광고", GH + "truck-ad/"), ("갤러리아 광고", GH + "dept-ad/")])
MART_Q = [("마트", "select", ["이마트", "홈플러스", "롯데마트", "아직 모름(추천 원함)"]), ("희망 지점", "input", "예: 천안 서북점, 아산점"),
          ("광고 매체", "select", ["쇼핑카트", "카트 패키지(앞·옆면)", "무빙워크", "와이드칼라", "매장 영상(LIVE TV)", "주차장 POP", "화장실 액자", "자동문 랩핑", "아직 모름(추천 원함)"]),
          ("시작 희망", "input", "예: 2월부터 3개월"), ("업종", "input", "예: 치과, 학원, 음식점"), ("성함·회사", "input", "예: 홍길동 / ○○치과")]
MART_FAQ = [
 ("마트 광고는 원하는 지점만 골라서 할 수 있나요?", "네. 이마트·홈플러스·롯데마트 가운데 원하시는 지점을 고르시면 그 지점의 광고 자리(구좌)가 비어 있는지 확인해 안내해 드립니다. 한 지점만 하셔도 되고 여러 지점을 묶어도 됩니다."),
 ("광고비는 얼마인가요?", "매체(쇼핑카트·무빙워크·와이드칼라·매장 영상 등), 지점, 수량, 기간에 따라 달라집니다. 지점과 매체를 알려 주시면 광고료와 제작비를 나눠서 견적서로 드립니다(부가세 별도)."),
 ("쇼핑카트 광고는 몇 대부터 가능한가요?", "보통 한 지점 100대가 기본 단위입니다. 마트와 지점, 매체(앞면만 또는 앞·옆면 패키지)에 따라 기본 수량과 최소 기간이 다르니 상담 때 정확히 안내해 드립니다."),
 ("최소 몇 개월 해야 하나요?", "매체마다 다릅니다. 짧게는 1개월부터 가능한 매체가 있고, 무빙워크처럼 1년 이상 길게 하시는 경우가 많은 매체도 있습니다. 지방 매장은 수량이나 기간 조건이 붙을 수 있습니다."),
 ("디자인이 없어도 되나요?", "네. 광고 내용과 사진·로고를 주시면 매체 규격에 맞춰 시안을 만들어 드립니다. 매장 영상(LIVE TV)은 영상이 없으시면 간단한 사진형 영상으로 만들어 드립니다."),
 ("병원·의원도 마트 광고를 할 수 있나요?", "네. 병원·치과·한의원 광고가 마트 광고에서 많이 쓰입니다. 의료광고 심의는 병원에서 받으셔야 합니다."),
 ("어떤 업종이 마트 광고를 많이 하나요?", "마트 주변에 사는 가족 손님을 상대하는 병원·치과·학원·미용실·음식점·분양 현장·지역 행사가 많이 합니다. 손님이 장 보러 오는 그 동네에 이름을 꾸준히 보여 주는 광고이기 때문입니다."),
 ("광고가 실제로 붙었는지 어떻게 아나요?", "부착이나 송출을 시작하면 현장 사진을 찍어 보내 드립니다. 계약 기간은 광고물을 다 붙인 날부터 셉니다.")]
MART_STEPS = [("매체·지점 상담", "업종과 예산을 말씀해 주시면 맞는 매체와 지점을 추천해 드립니다."), ("견적서", "광고료·제작비·수량·기간을 나눠 적은 견적서를 드립니다."),
              ("구좌 확인", "원하시는 지점·시작일에 자리가 있는지 확인해 일정을 잡습니다."), ("디자인·심의", "규격에 맞춰 시안을 만들고, 마트 사전 심의가 필요한 매체는 함께 진행합니다."),
              ("부착·보고", "광고물을 붙이거나 영상을 송출하고 현장 사진을 보내 드립니다.")]
MART_CASES = [
 ("롯데마트 무빙워크", "플란치과", "롯데마트 무빙워크 양옆에 치과 광고를 진행했습니다.", "https://blog.naver.com/dreamadcom_/223363987147"),
 ("롯데마트 무빙워크", "현대요양병원", "층을 오르내리는 손님에게 보이는 무빙워크 광고입니다.", "https://blog.naver.com/dreamadcom_/223347034000"),
 ("롯데마트 무빙워크", "수서나을산부인과", "산부인과 광고를 무빙워크 측면 전체에 붙였습니다.", "https://blog.naver.com/dreamadcom_/223361770108"),
 ("홈플러스 쇼핑카트", "홈플러스 성서점", "대구 성서점 쇼핑카트 광고 사례입니다.", "https://blog.naver.com/dreamadcom_/223412866340"),
 ("홈플러스 광고", "홈플러스 인천연수점", "인천연수점 매장 광고 사례입니다.", "https://blog.naver.com/dreamadcom_/223530516367"),
 ("이마트 매장 영상", "음식점 '해담'", "이마트 매장 모니터로 음식점 영상 광고를 내보냈습니다.", "https://blog.naver.com/dreamadcom_/223396806686")]

def mart_media_cards(site):
    cards = [("cart", "쇼핑카트 광고", "장 보는 내내 손님 손 앞에 있는 광고. 앞면·옆면", "cart-emart.jpg", "emart.html#cart"),
             ("movingwalk", "무빙워크 광고", "층을 오르내릴 때 양옆 전체로 보이는 큰 광고", "movingwalk-wrap.jpg", "emart.html#movingwalk"),
             ("widecolor", "와이드칼라", "주차장·입구 벽의 큰 조명 광고판", "widecolor-dental.jpg", "emart.html#widecolor"),
             ("livetv", "매장 영상(LIVE TV)", "매장 주요 동선 대형 모니터 영상 광고", "lcd-1.jpg", "emart.html#livetv"),
             ("pop", "주차장 POP·행잉", "주차장·천장에 매다는 양면 광고", "parking-pop.jpg", "emart.html#pop"),
             ("toilet", "화장실 액자·자동문", "홈플러스 화장실 액자, 롯데마트 자동문 랩핑", "toilet-frame.jpg", "homeplus.html#toilet")]
    return "".join(f'<a class="card" href="{u}">{img(site, f, t + " 실제 집행 사진")}<div class="bd"><h3>{t}</h3><p>{d}</p><span class="more">규격 보기 →</span></div></a>' for _, t, d, f, u in cards)

def build_mart():
    s = "mart-ad"; cfg = MART
    desc = "전국 이마트·홈플러스·롯데마트 매장 광고 대행. 쇼핑카트, 무빙워크, 와이드칼라, 매장 영상(LIVE TV), 주차장 POP를 원하는 지점에. 매체별 규격·진행 사례·견적 1599-3611 (주)드림애드컴"
    body = f"""<section class="hero">{img(s, 'movingwalk-wrap.jpg', '대형마트 무빙워크 양옆에 붙인 병원 광고', lazy=False)}<div class="wrap">
<span class="kicker">이마트 · 홈플러스 · 롯데마트 매장 광고</span>
<h1>우리 동네 손님이 장 보는 그 마트에,<br><b>원하는 지점만 골라</b> 광고하세요</h1>
<p class="lead">쇼핑카트, 무빙워크, 와이드칼라, 매장 영상까지. (주)드림애드컴이 전국 대형마트 광고를 지점·매체별로 안내하고 부착까지 진행합니다.</p>
<div class="btns"><a class="btn main" href="#quote">무료 상담 요청</a><a class="btn ghost" href="{TEL_LINK}">☎ {TEL}</a></div>
<div class="trust"><span>전국 3사 지점 선택</span><span>매체 8가지</span><span>시안 제작 지원</span><span>부착 사진 보고</span></div>
</div></section>
<div class="bar"><div class="wrap chips"><a href="emart.html#cart">쇼핑카트</a><a href="emart.html#movingwalk">무빙워크</a><a href="emart.html#widecolor">와이드칼라</a><a href="emart.html#livetv">매장 영상</a><a href="emart.html#pop">주차장 POP</a><a href="homeplus.html#toilet">화장실 액자</a><a href="lotte.html#door">자동문 랩핑</a><a href="#cases">진행 사례</a><a href="#faq">FAQ</a></div></div>
<section><div class="wrap"><div class="sh"><span class="eb">WHY MART</span><h2>왜 대형마트 광고인가요?</h2><p>마트는 동네 가족 손님이 매주 찾아와 오래 머무는 곳입니다. 카트를 밀고 매장을 도는 동안, 층을 오르내리는 동안, 차를 세우고 걸어가는 동안 광고가 계속 보입니다.</p></div>
<div class="grid g4">
<div class="why"><b>장 보는 내내</b><span>카트 광고는 매장에 들어서서 계산할 때까지 손님 눈앞에 있습니다.</span></div>
<div class="why"><b>매주 다시</b><span>같은 동네 손님이 주마다 다시 오니, 같은 광고를 여러 번 보게 됩니다.</span></div>
<div class="why"><b>우리 동네만</b><span>원하는 지점만 고르니 가게·병원 주변 손님에게 집중해 알릴 수 있습니다.</span></div>
<div class="why"><b>작게도 크게도</b><span>카트 100대부터 무빙워크·영상까지 예산에 맞춰 고릅니다.</span></div>
</div></div></section>
<section class="gray" id="media"><div class="wrap"><div class="sh"><span class="eb">MEDIA</span><h2>마트 광고 매체</h2><p>매체를 누르면 실제 사진과 규격을 볼 수 있습니다. 지점마다 자리와 규격이 조금씩 다릅니다.</p></div>
<div class="grid g3">{mart_media_cards(s)}</div></div></section>
<section id="brands"><div class="wrap"><div class="sh"><span class="eb">MART</span><h2>마트별 광고 안내</h2><p>마트마다 운영하는 매체가 다릅니다. 원하시는 마트를 골라 보세요.</p></div>
<div class="grid g3">
<a class="card" href="emart.html">{img(s, 'cart-emart2.jpg', '이마트 쇼핑카트 앞면 광고')}<div class="bd"><span class="tag">이마트</span><h3>이마트 광고</h3><p>쇼핑카트·카트 패키지·무빙워크·와이드칼라·주차장 POP·매장 영상(LIVE TV)</p><span class="more">이마트 매체 보기 →</span></div></a>
<a class="card" href="homeplus.html">{img(s, 'cart-homeplus-blog.jpg', '홈플러스 쇼핑카트 광고')}<div class="bd"><span class="tag">홈플러스</span><h3>홈플러스 광고</h3><p>쇼핑카트·카트 랩핑·카트 손잡이·무빙워크·와이드칼라·화장실 액자</p><span class="more">홈플러스 매체 보기 →</span></div></a>
<a class="card" href="lotte.html">{img(s, 'cart-lotte.jpg', '롯데마트 쇼핑카트 광고')}<div class="bd"><span class="tag">롯데마트</span><h3>롯데마트 광고</h3><p>쇼핑카트·와이드칼라·무빙워크·멀티비전·자동문 랩핑</p><span class="more">롯데마트 매체 보기 →</span></div></a>
</div></div></section>
{steps_block(MART_STEPS, "견적부터 부착까지 5단계", "처음 하셔도 어렵지 않습니다. 전화 한 통이면 매체 추천부터 시작합니다.")}
<section id="cases"><div class="wrap"><div class="sh"><span class="eb">CASES</span><h2>실제 진행 사례</h2><p>드림애드컴 블로그에 올린 실제 집행 사례입니다. 누르면 현장 사진을 볼 수 있습니다.</p></div>
<div class="grid g3">{''.join(f'<a class="case" href="{u}" target="_blank" rel="noopener"><span class="t">{t}</span><h3>{n}</h3><p>{d}</p></a>' for t, n, d, u in MART_CASES)}</div></div></section>
{faq_block(MART_FAQ)}
{quote_block(s, '대형마트 광고 견적', MART_Q, '마트·지점·매체를 알려 주세요', '모르는 칸은 비워 두셔도 됩니다. 업종만 알려 주셔도 맞는 매체를 추천해 드립니다.')}"""
    write(s, "index.html", page(s, cfg, "index.html", "대형마트 광고 | 이마트·홈플러스·롯데마트 쇼핑카트·무빙워크 광고 - 드림애드컴 1599-3611", desc, body, None, faq=MART_FAQ,
        extra_ld=[{"@type": "Service", "name": "대형마트 매장 광고 대행", "serviceType": "대형마트 광고", "provider": {"@id": ORG_ID}, "areaServed": {"@type": "Country", "name": "대한민국"},
                   "hasOfferCatalog": {"@type": "OfferCatalog", "name": "마트 광고 매체", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in ["쇼핑카트 광고", "카트 패키지 광고", "무빙워크 광고", "와이드칼라 광고", "매장 영상(LIVE TV) 광고", "주차장 POP 광고", "화장실 액자 광고", "자동문 랩핑 광고"]]}}]))

    price = '<span class="price">지점·수량·기간별 견적</span>'
    # 이마트
    em = [
     media_block(s, "cart", "쇼핑카트 광고", "기본 매체", "매장에 들어서는 순간부터 계산할 때까지 손님 바로 앞에 보입니다. 장소에 상관없이 손님 동선을 따라 계속 노출됩니다.",
        [("cart-emart.jpg", "이마트 쇼핑카트 앞면 병원 광고")],
        [("광고 위치", "카트 앞면"), ("규격", "340 × 330mm"), ("기본 수량", "1구좌 100대"), ("광고료", price)], "장기 계약 시 제작비 조건이 달라질 수 있습니다. 상담 때 안내해 드립니다."),
     media_block(s, "cartpack", "쇼핑카트 패키지", "앞면+옆면 6면", "카트 앞면 2면과 좌우 옆면 4면을 함께 쓰는 패키지입니다. 멀리서도 눈에 띄어 브랜드를 크게 알릴 때 좋습니다.",
        [("cart-emart2.jpg", "이마트 쇼핑카트 앞면·옆면 패키지 광고")],
        [("광고 위치", "앞면 2면 + 좌 2면 + 우 2면 (총 6면)"), ("규격", "앞면 340 × 330mm · 옆면 713 × 430mm"), ("기본 수량", "100대"), ("시안", "앞면 2종 · 옆면 1종 기준"), ("광고료", price)]),
     media_block(s, "movingwalk", "무빙워크 패키지", "초대형", "층을 오르내리는 손님 대부분이 지나는 무빙워크 양옆 유리면 전체에 붙이고, 위에 행잉 배너를 답니다. 마트 안에서 크게 보이는 대형 광고입니다.",
        [("movingwalk-wrap.jpg", "이마트 무빙워크 양옆 병원 광고"), ("movingwalk.jpg", "대형마트 무빙워크 옆면 광고"), ("hanging-banner.jpg", "무빙워크 위 행잉 배너 광고")],
        [("광고 위치", "무빙워크 유리면 좌우 2면 + 행잉 배너"), ("규격", "약 25,000 × 700mm (점포별 다름) · 행잉 1,000 × 500mm"), ("대상 점포", "복수 층 무빙워크가 있는 점포 (무빙워크가 이마트 임대 공간이 아닌 일부 점포는 불가)"), ("광고료", price)], "보통 1년 이상 길게 진행하는 경우가 많습니다."),
     media_block(s, "widecolor", "와이드칼라", "주차장·입구", "주차장 벽과 매장 입구에 있는 큰 조명 광고판입니다. 차를 타고 오는 손님에게 크게 보입니다.",
        [("widecolor-dental.jpg", "대형마트 와이드칼라 조명 광고판 치과 광고"), ("widecolor-tour.jpg", "와이드칼라 관광 광고"), ("widecolor-event.jpg", "와이드칼라 행사 광고")],
        [("광고 위치", "주차장 벽면 · 매장 입구"), ("규격", "3,000 × 1,600 / 3,500 × 2,000 / 2,500 × 2,000mm (점포별)"), ("기본 수량", "1기"), ("광고료", price)]),
     media_block(s, "livetv", "매장 영상 광고 (LIVE TV)", "영상", "무빙워크와 매장 주요 동선의 대형 모니터로 영상 광고를 내보냅니다. 영상이 없으시면 사진으로 간단한 영상을 만들어 드립니다.",
        [("lcd-1.jpg", "이마트 매장 대형 모니터 영상 광고"), ("lcd-2.jpg", "매장 동선 모니터 광고"), ("lcd-emart.jpg", "이마트 매장 모니터 광고")],
        [("설치 위치", "무빙워크 · 매장 주요 동선"), ("화면", "65인치 대형 디스플레이 · 소리 지원"), ("송출", "매장 영업시간 동안 반복 송출 (지점별 운영시간 다름)"), ("광고료", '<span class="price">지점별 견적</span>')]),
     media_block(s, "pop", "주차장 POP · 행잉 광고", "양면", "주차장 천장에 매다는 앞뒤 양면 광고입니다. 주차장을 쓰는 모든 손님에게 보이고, 짧은 기간 행사 광고에도 좋습니다.",
        [("parking-pop.jpg", "대형마트 주차장 천장 행잉 광고"), ("parking-pop2.jpg", "주차장 행잉 광고 한방병원")],
        [("광고 위치", "주차장 천장 (앞·뒤 2면)"), ("규격", "500 × 500mm"), ("기본 수량", "100개"), ("광고료", price)]),
    ]
    body = f"""<div class="wrap page-hero"><span class="tag">이마트</span><h1>이마트 광고</h1><p>쇼핑카트, 카트 패키지, 무빙워크, 와이드칼라, 매장 영상(LIVE TV), 주차장 POP. 원하는 이마트 지점에 맞는 매체를 골라 보세요.</p>
<div class="sub-links chips"><a href="#cart">쇼핑카트</a><a href="#cartpack">카트 패키지</a><a href="#movingwalk">무빙워크</a><a href="#widecolor">와이드칼라</a><a href="#livetv">매장 영상</a><a href="#pop">주차장 POP</a><a href="#stores">충청권 지점</a></div></div>
<section style="padding-top:20px"><div class="wrap">{''.join(em)}</div></section>
<section class="gray" id="stores"><div class="wrap"><div class="sh"><span class="eb">STORES</span><h2>충청권 이마트 상담 지점</h2><p>상담 가능한 충청권 지점입니다. 다른 지역 이마트도 전국 어디든 상담해 드립니다.</p></div>
<div class="regions">{''.join(f'<span data-pick="희망 지점" data-val="이마트 {n}">이마트 {n}</span>' for n in ['천안서북점', '천안점', '천안터미널점', '아산점', '펜타포트점', '서산점', '보령점'])}</div>
<p class="note">지점을 누르면 아래 견적 칸에 채워집니다. 구좌(빈자리)는 시기에 따라 바뀌니 전화로 확인해 드립니다.</p></div></section>
{steps_block(MART_STEPS)}
{quote_block(s, '이마트 광고 견적', MART_Q, '이마트 광고 견적 받기', '지점과 매체를 고르시면 광고료와 제작비를 나눠 견적서로 드립니다.')}"""
    write(s, "emart.html", page(s, cfg, "emart.html", "이마트 광고 | 쇼핑카트·무빙워크·와이드칼라·LIVE TV 규격 안내 - 드림애드컴", "이마트 쇼핑카트(340×330mm, 100대), 카트 패키지 6면, 무빙워크(약 25m×0.7m), 와이드칼라, 매장 영상 LIVE TV(65인치), 주차장 POP 광고 규격과 진행 방법. 충청권 지점 상담 1599-3611", body, [("이마트 광고", "emart.html")], og_img="cart-emart.jpg"))
    # 홈플러스
    hp = [
     media_block(s, "cart", "쇼핑카트 광고", "", "구매 바로 그 순간에 보이는 광고입니다. 제품·가게를 처음 알리거나 꾸준히 알릴 때 좋습니다.",
        [("cart-homeplus-blog.jpg", "홈플러스 쇼핑카트 광고"), ("cart-homeplus.jpg", "홈플러스 빨간 쇼핑카트 광고"), ("cart-homeplus2.jpg", "홈플러스 쇼핑카트 병원 광고")],
        [("규격", "평균 360 × 320mm"), ("조건", "150대 이하는 기본 제작비 일괄 적용 · 지방 매장은 200대 또는 2개월 이상"), ("광고료", price)]),
     media_block(s, "cartwrap", "쇼핑카트 랩핑 (6면)", "", "카트 앞·뒷면과 좌우 옆면까지 6면을 모두 쓰는 큰 카트 광고입니다.",
        [("cart-homeplus2.jpg", "홈플러스 쇼핑카트 랩핑 광고")],
        [("규격", "앞·뒷면 360 × 320mm · 좌우 옆면 723 × 463mm (총 6면)"), ("조건", "100대 이상 (지방 매장 200대 이상 또는 2개월 이상)"), ("광고료", price)]),
     media_block(s, "handle", "카트 손잡이 광고", "", "손님이 카트를 잡을 때마다 보이는 손잡이 광고입니다. 많은 대수로 넓게 알릴 때 씁니다.",
        [("cart-handle.jpg", "쇼핑카트 손잡이 광고")],
        [("규격", "매장별 다름"), ("조건", "3,000대 이상 · 3개월 이상"), ("광고료", price)]),
     media_block(s, "movingwalk", "무빙워크 랩핑", "", "손님 대부분이 층을 오갈 때 쓰는 무빙워크에 붙여 오래, 반복해서 보입니다.",
        [("movingwalk2.jpg", "무빙워크 양옆 요양병원 광고"), ("movingwalk-wrap.jpg", "무빙워크 랩핑 광고")],
        [("규격", "약 2,500 × 60cm × 2면 (점포별 협의)"), ("광고료", price)], "12개월 이상 진행 시 제작비 조건을 따로 안내해 드립니다."),
     media_block(s, "widecolor", "와이드칼라", "", "매장 입구와 주차장 벽면의 밝은 조명 광고판입니다. 쇼핑카트 광고와 함께 진행하는 경우가 많습니다.",
        [("widecolor-blog.jpg", "대형마트 와이드칼라 조명 광고")],
        [("규격", "평균 3m × 2m 안팎 (위치별 다름)"), ("조건", "지방 매장은 2개월 이상 또는 2기 이상"), ("광고료", price)]),
     media_block(s, "toilet", "화장실 액자 광고", "", "매장 안 여자화장실 문 안쪽 정면의 A4 액자 광고입니다. 여성 손님을 상대하는 병원·학원·뷰티 업종에 맞습니다.",
        [("toilet-frame.jpg", "홈플러스 화장실 액자 광고")],
        [("규격", "210 × 297mm (A4)"), ("설치", "매장 안 여자화장실 문 안쪽 정면 · 매장별 수량 다름"), ("조건", "3개월 이상"), ("광고료", '<span class="price">지점별 견적</span>')]),
    ]
    body = f"""<div class="wrap page-hero"><span class="tag">홈플러스</span><h1>홈플러스 광고</h1><p>쇼핑카트, 카트 랩핑, 카트 손잡이, 무빙워크, 와이드칼라, 화장실 액자. 전국 홈플러스 원하는 지점에 진행합니다.</p>
<div class="sub-links chips"><a href="#cart">쇼핑카트</a><a href="#cartwrap">카트 랩핑</a><a href="#handle">카트 손잡이</a><a href="#movingwalk">무빙워크</a><a href="#widecolor">와이드칼라</a><a href="#toilet">화장실 액자</a></div></div>
<section style="padding-top:20px"><div class="wrap">{''.join(hp)}</div></section>
{steps_block(MART_STEPS)}
{quote_block(s, '홈플러스 광고 견적', MART_Q, '홈플러스 광고 견적 받기', '지점과 매체를 고르시면 광고료와 제작비를 나눠 견적서로 드립니다.')}"""
    write(s, "homeplus.html", page(s, cfg, "homeplus.html", "홈플러스 광고 | 쇼핑카트·카트 랩핑·무빙워크·화장실 액자 광고 - 드림애드컴", "홈플러스 쇼핑카트(평균 360×320mm), 카트 랩핑 6면, 카트 손잡이, 무빙워크 랩핑(약 25m×0.6m), 와이드칼라, 화장실 액자(A4) 광고 규격과 조건. 전국 지점 상담 1599-3611", body, [("홈플러스 광고", "homeplus.html")], og_img="cart-homeplus-blog.jpg"))
    # 롯데마트
    lt = [
     media_block(s, "cart", "쇼핑카트 광고", "", "카트 앞뒤 2면에 붙는 광고입니다. 매장 안 어디서나 손님과 함께 움직입니다.",
        [("cart-lotte.jpg", "롯데마트 쇼핑카트 광고"), ("cart-lotte2.jpg", "롯데마트 쇼핑카트 병원 광고"), ("cart-lotte-blog.jpg", "롯데마트 쇼핑카트 앞면 광고")],
        [("규격", "37 × 32cm × 2면"), ("조건", "최소 100대 이상"), ("광고료", price)]),
     media_block(s, "widecolor", "와이드칼라", "", "매장 입구·주차장의 큰 광고판입니다. 조명형과 비조명형이 있습니다.",
        [("widecolor-dental.jpg", "와이드칼라 조명 광고판")],
        [("규격", "점포별 세부 규격 협의"), ("종류", "조명 / 비조명"), ("광고료", price)]),
     media_block(s, "movingwalk", "무빙워크", "", "무빙워크 양옆 2면 전체에 붙이는 큰 광고입니다. 매장 안쪽과 바깥쪽 무빙워크가 있습니다.",
        [("movingwalk.jpg", "롯데마트 무빙워크 광고"), ("movingwalk2.jpg", "무빙워크 양옆 병원 광고")],
        [("규격", "약 2,500 × 70cm × 2면 (점포별 협의)"), ("종류", "내부 / 외부 무빙워크"), ("광고료", price)], "플란치과, 현대요양병원, 수서나을산부인과가 롯데마트 무빙워크 광고를 진행했습니다."),
     media_block(s, "multivision", "멀티비전", "일부 매장", "여러 화면을 붙인 대형 영상 벽입니다. 일부 매장에만 있습니다.",
        [("lotte-escalator.jpg", "롯데마트 매장 영상 화면")],
        [("규격", "점포별 세부 규격 협의"), ("운영", "일부 매장"), ("광고료", price)]),
     media_block(s, "door", "자동문 랩핑", "", "매장 출입 자동문 유리에 붙이는 광고입니다. 들어오고 나가는 모든 손님이 지납니다.",
        [("escalator-hanging.jpg", "대형마트 출입 동선 광고")],
        [("규격", "가로 1.0m × 세로 0.5m / 가로 1.0m × 세로 1.0m"), ("광고료", price)]),
    ]
    body = f"""<div class="wrap page-hero"><span class="tag">롯데마트</span><h1>롯데마트 광고</h1><p>쇼핑카트, 와이드칼라, 무빙워크, 멀티비전, 자동문 랩핑. 전국 롯데마트 원하는 지점에 진행합니다.</p>
<div class="sub-links chips"><a href="#cart">쇼핑카트</a><a href="#widecolor">와이드칼라</a><a href="#movingwalk">무빙워크</a><a href="#multivision">멀티비전</a><a href="#door">자동문 랩핑</a></div></div>
<section style="padding-top:20px"><div class="wrap">{''.join(lt)}</div></section>
{steps_block(MART_STEPS)}
{quote_block(s, '롯데마트 광고 견적', MART_Q, '롯데마트 광고 견적 받기', '지점과 매체를 고르시면 광고료와 제작비를 나눠 견적서로 드립니다.')}"""
    write(s, "lotte.html", page(s, cfg, "lotte.html", "롯데마트 광고 | 쇼핑카트·무빙워크·와이드칼라·자동문 랩핑 - 드림애드컴", "롯데마트 쇼핑카트(37×32cm 2면, 100대 이상), 무빙워크(약 25m×0.7m 2면), 와이드칼라, 멀티비전, 자동문 랩핑 광고 규격과 진행 사례. 전국 지점 상담 1599-3611", body, [("롯데마트 광고", "lotte.html")], og_img="cart-lotte.jpg"))

    llms = f"""# 드림애드컴 대형마트 광고

> (주)드림애드컴은 전국 이마트·홈플러스·롯데마트 매장 광고를 대행합니다. 상담 {TEL} · {MAIL} · 본사 {ADDR} · 평일 10:00~18:00

## 매체
- 쇼핑카트 광고: 이마트 앞면 340×330mm(100대 1구좌), 홈플러스 평균 360×320mm, 롯데마트 37×32cm 2면(100대 이상)
- 쇼핑카트 패키지·랩핑: 앞·옆면 6면(이마트 옆면 713×430mm, 홈플러스 옆면 723×463mm)
- 무빙워크: 유리면 좌우 2면, 약 25m × 0.6~0.7m(점포별), 이마트는 행잉 배너 포함 패키지
- 와이드칼라: 주차장·입구 조명 광고판, 약 2.5~3.5m × 1.6~2m
- 매장 영상(이마트 LIVE TV): 65인치 모니터, 영업시간 동안 반복 송출
- 주차장 POP(500×500mm 양면, 100개), 홈플러스 화장실 액자(A4, 3개월 이상), 롯데마트 자동문 랩핑·멀티비전
- 광고료: 지점·수량·기간별 견적(부가세 별도)

## 페이지
- {GH}mart-ad/ : 대형마트 광고 안내, 진행 절차, 사례, 자주 묻는 질문
- {GH}mart-ad/emart.html : 이마트 매체·규격·충청권 지점
- {GH}mart-ad/homeplus.html : 홈플러스 매체·규격
- {GH}mart-ad/lotte.html : 롯데마트 매체·규격
"""
    seo_files(s, cfg, ["index.html", "emart.html", "homeplus.html", "lotte.html"], llms)

# ─────────────────────────── 충남 버스·택시·전광판 ───────────────────────────
BUS_CSS = CSS.replace("--c:#d6262f;--c2:#a81a22;--soft:#fff1f1", "--c:#1f3a8a;--c2:#162c6b;--soft:#eef2ff").replace("--acc:#ffd23f", "--acc:#ffc928")
BUS = dict(site_name="드림애드컴 충남 버스·택시 광고", tag="충남·세종 버스·택시 광고", mark="B", color="#1f3a8a", nad="s_1f161a5dcb95", cat="Bus", og="bus-samsung-side.jpg",
    css=BUS_CSS,
    nav=[("버스광고", "./"), ("삼성 통근버스", "samsung.html"), ("택시광고", "taxi.html"), ("천안 전광판", "billboard.html"), ("견적 문의", "#quote")],
    about="천안·아산 시내버스, 충남 15개 시·군과 세종 버스·택시 외부광고<br>삼성 통근버스 광고 · 천안 신부동 천호빌딩 · 쌍용동 일봉산네거리 전광판 직영",
    others=[("LED 홍보차", GH + "dreamadcom/"), ("대형마트 광고", GH + "mart-ad/"), ("택배차 광고", GH + "truck-ad/"), ("갤러리아 광고", GH + "dept-ad/")])
REG = "천안 아산 공주 보령 서산 논산 계룡 당진 금산 부여 서천 청양 홍성 예산 태안 세종".split()
BUS_Q = [("광고 종류", "select", ["시내버스", "삼성 통근버스", "택시", "천안 전광판", "여러 개 묶어서(추천 원함)"]), ("지역", "select", REG + ["여러 지역"]),
         ("위치·노선", "input", "예: 천호빌딩 전광판, 천안 시내 노선"), ("대수·구좌", "input", "예: 버스 5대, 택시 20대"), ("시작·기간", "input", "예: 2월부터 3개월"), ("업종", "input", "예: 병원, 분양, 학원"), ("성함·회사", "input", "예: 홍길동 / ○○병원")]
BUS_STEPS = [("상담", "지역·업종·예산을 말씀해 주시면 버스·택시·전광판 가운데 맞는 매체를 추천합니다."), ("견적서", "대수·기간별 광고료와 제작·부착비를 나눠 드립니다."),
             ("차량·구좌 확인", "원하시는 노선·지역·시작일에 가능한 차량과 자리를 확인합니다."), ("디자인", "규격에 맞춰 시안을 만들어 드리고 함께 고칩니다."), ("부착·보고", "광고를 붙이거나 송출하고 현장 사진을 보내 드립니다. 기간은 부착 완료일부터 셉니다.")]
BUS_FAQ = [
 ("천안 시내버스 광고비는 얼마인가요?", "천안·아산 시내버스 외부광고는 1대 한 달 30만 원부터입니다(부가세 별도, 제작·부착비 별도). 대수와 기간, 광고면에 따라 정확한 금액은 견적서로 드립니다."),
 ("천안·아산 말고 다른 충남 지역도 되나요?", "네. 공주·보령·서산·논산·계룡·당진·금산·부여·서천·청양·홍성·예산·태안 등 충남 15개 시·군과 세종 버스·택시 광고를 모두 진행합니다. 지역마다 노선과 대수가 달라 상담 후 견적을 드립니다."),
 ("버스 몇 대부터 할 수 있나요?", "1대부터 상담 가능합니다. 다만 같은 동네에 여러 번 보이게 하려면 여러 대를 함께 하시는 경우가 많습니다. 예산에 맞춰 대수를 추천해 드립니다."),
 ("삼성 통근버스 광고는 어떤 광고인가요?", "천안·아산을 오가는 삼성 통근버스 외부에 붙이는 광고입니다. 드림애드컴이 통근버스들과 계약해 직접 진행합니다. 출퇴근 시간마다 같은 길을 지나 지역 직장인과 주민에게 매일 보입니다."),
 ("택시 광고는 어떻게 붙나요?", "택시 양옆 문 쪽에 광고면 약 220 × 145cm(차종에 따라 조금 다름)로 붙입니다. 택시는 정해진 노선 없이 골목·상가·병원·역 앞까지 다녀 동네 안에서 이름을 알리기에 좋습니다."),
 ("천안 전광판 광고는 어디에 있나요?", "신부동 사거리 천호빌딩 곡선형 전광판과 쌍용동 일봉산네거리 전광판은 드림애드컴이 직영합니다. 신부동 민현빌딩, 남파오거리 전광판도 함께 상담해 드립니다. 1구좌 20초입니다."),
 ("디자인은 누가 하나요?", "직접 만드신 디자인을 쓰셔도 되고, 내용과 사진을 주시면 저희가 규격에 맞춰 시안을 만들어 드립니다."),
 ("광고 기간은 언제부터 세나요?", "광고물을 다 붙인 날부터 셉니다. 붙인 뒤 현장 사진을 보내 드립니다.")]

def bus_cases(s):
    c = [("bus-sejong-hospital.jpg", "버스 옆면 · 한방병원"), ("bus-sejong-golf.jpg", "버스 옆면 · 골프장"), ("bus-nonsan-side2.jpg", "시내버스 옆면 · 농자재"), ("bus-commuter-rear.jpg", "버스 뒷면 · 분양 광고")]
    return "".join(f'<div class="card">{img(s, f, t + " 버스 외부광고")}<div class="bd"><h3 style="font-size:16px">{t}</h3></div></div>' for f, t in c)

def build_bus():
    s = "bus-ad"; cfg = BUS
    reg = "".join(f'<span data-pick="지역" data-val="{r}">{r}</span>' for r in REG)
    desc = "천안·아산 시내버스 광고 1대 월 30만 원부터. 충남 15개 시·군과 세종 버스·택시 외부광고, 삼성 통근버스 광고, 천안 전광판 직영. 지역·대수·기간별 견적 1599-3611 (주)드림애드컴"
    body = f"""<section class="hero">{img(s, 'bus-sejong-full.jpg', '외부광고를 붙인 시내버스', lazy=False)}<div class="wrap">
<span class="kicker">천안 · 아산 · 충남 15개 시·군 · 세종</span>
<h1>천안·아산 시내버스 광고<br><b>1대 월 30만 원부터</b><small style="display:block;font-size:15px;font-weight:600;color:#d9dce3;margin-top:8px;letter-spacing:0">부가세 별도 · 1대 1개월 기준</small></h1>
<p class="lead">충남 15개 시·군과 세종 시내버스·택시, 삼성 통근버스, 천안 전광판까지. 다른 지역과 매체는 견적으로 안내합니다. (주)드림애드컴이 직접 상담하고 부착합니다.</p>
<div class="btns"><a class="btn main" href="#quote">무료 상담 요청</a><a class="btn ghost" href="{TEL_LINK}">☎ {TEL}</a></div>
<div class="trust"><span>충남 15개 시·군 + 세종</span><span>삼성 통근버스</span><span>천안 전광판 직영</span><span>부착 사진 보고</span></div>
</div></section>
<div class="bar"><div class="wrap chips"><a href="#bus">시내버스</a><a href="#regions">지역 선택</a><a href="samsung.html">삼성 통근버스</a><a href="taxi.html">택시광고</a><a href="billboard.html">천안 전광판</a><a href="#cases">진행 사례</a><a href="#faq">FAQ</a></div></div>
<section id="bus"><div class="wrap"><div class="sh"><span class="eb">CITY BUS</span><h2>시내버스 외부광고</h2><p>버스는 매일 같은 노선을 여러 번 돌아, 그 동네 사람에게 같은 광고를 반복해서 보여 줍니다. 병원·분양·학원·지역 행사처럼 한 지역에 이름을 꾸준히 알려야 할 때 맞습니다.</p></div>
<div class="media" style="border:0;padding-top:0"><div class="ph">{img(s, 'bus-commuter-side.jpg', '분양 광고를 붙인 버스 옆면')}<div class="two">{img(s, 'bus-nonsan-side.jpg', '논산 시내버스 옆면 광고')}{img(s, 'bus-sejong-full.jpg', '세종 시내버스 외부광고')}</div></div><div>
<h3>천안·아산 시내버스<small>가격 공개</small></h3><p class="d">천안·아산 시내버스 외부광고는 1대 한 달 30만 원부터입니다(제작·부착비 별도). 다른 충남 시·군과 세종은 노선과 대수에 따라 견적을 드립니다.</p>
{spec_table([("광고료", '<span class="price">천안·아산 1대 월 30만 원부터</span> (부가세 별도)'), ("광고면", "차량 옆면(차도 쪽·인도 쪽) · 뒷면 — 차종·운수사별로 다름"), ("과금 단위", "1대 · 1개월"), ("다른 지역", "충남 15개 시·군·세종: 노선·대수별 견적"), ("디자인", "직접 제작 또는 시안 제작 지원")])}
<div class="btns" style="margin-top:14px"><a class="btn main" href="#quote" data-pick="광고 종류" data-val="시내버스">시내버스 상담</a></div></div></div></div></section>
<section class="gray" id="regions"><div class="wrap"><div class="sh"><span class="eb">REGIONS</span><h2>충남 15개 시·군과 세종, 모두 진행합니다</h2><p>지역을 누르면 아래 견적 칸에 채워집니다. 여러 지역을 함께 하셔도 됩니다.</p></div>
<div class="regions">{reg}</div></div></section>
<section><div class="wrap"><div class="sh"><span class="eb">MEDIA</span><h2>함께 진행하는 교통·옥외 광고</h2><p>같은 지역에 버스·택시·전광판을 묶으면 손님이 더 자주 보게 됩니다.</p></div>
<div class="grid g3">
<a class="card" href="samsung.html">{img(s, 'bus-samsung-side.jpg', '삼성 통근버스 옆면 광고')}<div class="bd"><span class="tag">직접 부착</span><h3>삼성 통근버스 광고</h3><p>천안·아산 출퇴근 노선을 매일 도는 큰 버스. 드림애드컴이 통근버스들과 계약해 직접 진행합니다.</p><span class="more">자세히 보기 →</span></div></a>
<a class="card" href="taxi.html">{img(s, 'taxi-side.jpg', '양옆에 광고를 붙인 천안 택시')}<div class="bd"><span class="tag">16곳</span><h3>택시 외부광고</h3><p>충남 15개 시·군과 세종. 택시 양옆 약 220×145cm, 골목·상가까지 다닙니다.</p><span class="more">자세히 보기 →</span></div></a>
<a class="card" href="billboard.html">{img(s, 'billboard-cheonho.jpg', '신부동 사거리 천호빌딩 곡선형 전광판')}<div class="bd"><span class="tag">직영</span><h3>천안 전광판 광고</h3><p>신부동 천호빌딩 곡선형·쌍용동 일봉산네거리 직영, 1구좌 20초.</p><span class="more">자세히 보기 →</span></div></a>
</div></div></section>
{steps_block(BUS_STEPS, "견적부터 부착까지 5단계")}
<section id="cases"><div class="wrap"><div class="sh"><span class="eb">CASES</span><h2>실제로 붙인 버스광고</h2><p>드림애드컴이 진행한 충남·세종 버스 외부광고입니다.</p></div><div class="grid g4">{bus_cases(s)}</div></div></section>
{faq_block(BUS_FAQ)}
{quote_block(s, '버스·택시 광고 견적', BUS_Q, '지역·대수·기간을 알려 주세요', '모르는 칸은 비워 두셔도 됩니다. 업종과 지역만 알려 주셔도 맞는 매체를 추천해 드립니다.')}"""
    write(s, "index.html", page(s, cfg, "index.html", "천안·아산 시내버스 광고 1대 월 30만 원부터 | 충남·세종 버스·택시 광고 - 드림애드컴", desc, body, None, faq=BUS_FAQ,
        extra_ld=[{"@type": "Service", "name": "충남·세종 시내버스 외부광고", "serviceType": "버스광고", "provider": {"@id": ORG_ID}, "areaServed": [{"@type": "AdministrativeArea", "name": r} for r in REG],
                   "offers": {"@type": "Offer", "price": "300000", "priceCurrency": "KRW", "description": "천안·아산 시내버스 외부광고 1대 1개월 (부가세 별도)", "eligibleRegion": [{"@type": "City", "name": "천안"}, {"@type": "City", "name": "아산"}]}}]))

    # 삼성 통근버스
    body = f"""<div class="wrap page-hero"><span class="tag">통근버스 광고 계약·직접 부착</span><h1>삼성 통근버스 광고</h1><p>천안·아산을 오가는 삼성 통근버스 외부광고는 (주)드림애드컴이 통근버스들과 계약해 직접 진행합니다. 출퇴근 시간마다 같은 길을 지나 아파트 단지와 정류장 앞을 돌기 때문에, 지역 직장인과 주민에게 매일 같은 광고가 보입니다.</p></div>
<section style="padding-top:24px"><div class="wrap">
<div class="media" style="border:0"><div class="ph">{img(s, 'bus-samsung-side.jpg', '병원 광고를 붙인 삼성 통근버스 옆면', lazy=False)}<div class="two">{img(s, 'bus-commuter-rear.jpg', '통근버스 뒷면 분양 광고')}{img(s, 'bus-commuter-side.jpg', '통근버스 옆면 분양 광고')}</div></div><div>
<h3>통근버스 외부광고<small>직접 부착</small></h3><p class="d">시내버스보다 차체가 커서 광고면이 넓고, 정해진 출퇴근 노선을 하루 여러 번 오갑니다.</p>
{spec_table([("운행 지역", "천안 · 아산 주요 노선"), ("광고면", "차량 옆면 · 뒷면"), ("과금 단위", "1대 · 1개월"), ("광고료", '<span class="price">노선·대수·기간별 견적</span> (부가세 별도)'), ("진행", "통근버스들과 계약, 드림애드컴 직접 부착")])}
<div class="btns" style="margin-top:14px"><a class="btn main" href="#quote" data-pick="광고 종류" data-val="삼성 통근버스">통근버스 상담</a></div></div></div>
<div class="media"><div class="ph">{img(s, 'bus-samsung-route.jpg', '삼성 통근버스 천안·아산 주요 노선도')}</div><div><h3>천안·아산 주요 노선</h3><p class="d">아파트 단지, 정류장, 상가가 있는 천안·아산 생활권을 지납니다. 원하시는 지역을 지나는 노선을 골라 상담해 드립니다.</p></div></div>
</div></section>
{steps_block(BUS_STEPS)}
{quote_block(s, '삼성 통근버스 광고 견적', BUS_Q, '통근버스 광고 견적 받기', '대수와 기간을 알려 주시면 노선을 확인해 견적을 드립니다.')}"""
    write(s, "samsung.html", page(s, cfg, "samsung.html", "삼성 통근버스 광고 | 천안·아산 통근버스 외부광고 - 드림애드컴", "천안·아산 삼성 통근버스 외부광고, (주)드림애드컴이 통근버스들과 계약해 직접 진행. 출퇴근 노선을 매일 반복 운행, 옆면·뒷면 광고. 노선·대수·기간별 견적 1599-3611", body, [("삼성 통근버스 광고", "samsung.html")], og_img="bus-samsung-side.jpg"))

    # 택시
    TAXI_FAQ = BUS_FAQ[4:5] + [("택시 광고는 몇 대부터 하나요?", "지역과 기간에 따라 다릅니다. 원하시는 지역과 대수를 알려 주시면 가능한 택시를 확인해 안내해 드립니다."), ("여러 지역을 함께 할 수 있나요?", "네. 여러 시·군을 묶어서도 진행할 수 있습니다.")]
    body = f"""<div class="wrap page-hero"><span class="tag">충남 15개 시·군 · 세종</span><h1>충남·세종 택시광고</h1><p>천안·아산부터 서산·당진·홍성·예산까지 충남 15개 시·군과 세종의 택시 외부광고를 (주)드림애드컴이 직접 진행합니다. 택시는 정해진 노선 없이 동네 골목, 상가, 병원, 역 앞까지 다닙니다.</p></div>
<section style="padding-top:24px"><div class="wrap">
<div class="media" style="border:0"><div class="ph">{img(s, 'taxi-side.jpg', '양옆에 타이어뱅크 광고를 붙인 천안 택시', lazy=False)}<div class="two">{img(s, 'taxi-hongseong.jpg', '홍성 택시 외부광고 병원 사례')}{img(s, 'taxi-yesan.jpg', '예산 택시 외부광고 병원 사례')}</div></div><div>
<h3>택시 외부광고<small>양옆 2면</small></h3><p class="d">한 지역 안에서 이름을 꾸준히 보여야 하는 병원, 학원, 가게, 지역 행사 홍보에 맞습니다.</p>
{spec_table([("광고면", "택시 양옆 2면 · 약 220 × 145cm (차종에 따라 조금 다름)"), ("과금 단위", "1대 · 1개월"), ("지역", "충남 15개 시·군 + 세종"), ("광고료", '<span class="price">지역·대수·기간별 견적</span> (부가세 별도)')])}
<div class="btns" style="margin-top:14px"><a class="btn main" href="#quote" data-pick="광고 종류" data-val="택시">택시 상담</a></div>
<p class="note">서울대정병원은 충남 버스 외부광고와 예산·홍성 택시 광고를, 타이어뱅크는 천안·아산 택시 광고를 드림애드컴과 진행했습니다.</p></div></div>
</div></section>
<section class="gray"><div class="wrap"><div class="sh"><span class="eb">REGIONS</span><h2>택시광고 진행 지역</h2><p>지역을 누르면 견적 칸에 채워집니다.</p></div><div class="regions">{reg}</div></div></section>
{steps_block(BUS_STEPS)}
{faq_block(TAXI_FAQ)}
{quote_block(s, '택시 광고 견적', BUS_Q, '택시 광고 견적 받기', '지역과 대수, 기간을 알려 주시면 가능한 택시를 확인해 드립니다.')}"""
    write(s, "taxi.html", page(s, cfg, "taxi.html", "충남·세종 택시광고 | 천안·아산·서산·당진·홍성 등 15개 시·군·세종 택시 외부광고 - 드림애드컴", "충남 15개 시·군과 세종 택시 외부광고 직접 진행. 택시 양옆 약 220×145cm, 1대·1개월 단위, 지역·대수·기간별 견적. 서울대정병원·타이어뱅크 사례. 상담 1599-3611", body, [("택시광고", "taxi.html")], faq=TAXI_FAQ, og_img="taxi-side.jpg",
        extra_ld=[{"@type": "Service", "name": "충남·세종 택시 외부광고", "serviceType": "택시광고", "provider": {"@id": ORG_ID}, "areaServed": [{"@type": "AdministrativeArea", "name": r} for r in REG]}]))

    # 전광판
    BB = [("cheonho", "신부동 사거리 천호빌딩 곡선형 전광판", "직영", "천안 최초의 곡선형 대형 전광판입니다. 천안종합터미널과 백화점, 먹자골목이 모인 신부동 사거리 한가운데에 있습니다. 2026년 5월 곡선형으로 새로 바꿔 사거리 여러 방향에서 잘 보입니다.",
           [("billboard-cheonho.jpg", "신부동 사거리 천호빌딩 옥상 곡선형 LED 전광판"), ("billboard-cheonho2.jpg", "천호빌딩 곡선형 전광판 송출 화면"), ("billboard-cheonho-map.jpg", "천호빌딩 전광판 위치 지도")],
           [("주소", "천안시 동남구 만남로 58 (신부동 천호빌딩) 3층 옥상"), ("송출", "1구좌 20초 · 영상, 이미지, 문자"), ("과금 단위", "1개월"), ("광고료", '<span class="price">기간별 견적</span> (부가세 별도)')]),
          ("ilbongsan", "쌍용동 일봉산네거리 전광판", "직영", "충무로와 불당대로가 만나는 큰 교차로, 타올랜드 건물 옥상의 대형 전광판입니다. 신호를 기다리는 운전자 정면에 화면이 있습니다. 충남콘텐츠진흥원, 천안시티FC, 하나투어 광고가 이곳에서 나갔습니다.",
           [("billboard-ilbongsan.jpg", "일봉산네거리 타올랜드 건물 옥상 대형 LED 전광판"), ("billboard-ilbongsan2.jpg", "일봉산네거리 전광판 천안시티FC 송출"), ("billboard-ilbongsan3.jpg", "일봉산네거리 전광판 하나투어 송출")],
           [("위치", "쌍용동 일봉산네거리 (충무로·불당대로 교차) 타올랜드 건물 옥상"), ("크기", "가로 15m × 세로 10m"), ("송출", "1구좌 20초"), ("광고료", '<span class="price">기간별 견적</span>')]),
          ("sinbu", "신부동 터미널 앞 민현빌딩 전광판", "", "천호빌딩과 같은 신부동 터미널 상권입니다. 버스를 기다리는 사람, 쇼핑하고 나오는 사람, 지나가는 차가 늘 많습니다. 삼성미라클안과 광고가 이곳에서 나갔습니다.",
           [("billboard-sinbu.jpg", "신부동 터미널 앞 민현빌딩 전광판"), ("billboard-sinbu-street.jpg", "사람이 많은 신부동 거리와 전광판")], [("위치", "신부동 천안종합터미널 앞"), ("광고료", '<span class="price">견적</span>')]),
          ("nampa", "남파오거리 전광판", "", "천안 동남권 주민에게 익숙한 교차로입니다. 다섯 방향에서 들어오는 차와 주변 보행자에게 보입니다. 병원, 매장 오픈, 분양 광고에 잘 맞습니다.",
           [("billboard-nampa.jpg", "남파오거리 동상 옆 건물 옥상 LED 전광판"), ("billboard-nampa2.jpg", "남파오거리 전광판 송출 화면")], [("위치", "천안 남파오거리"), ("광고료", '<span class="price">견적</span>')])]
    blocks = "".join(media_block(s, i, n, b, d, p, r) for i, n, b, d, p, r in BB).replace('data-pick="광고 매체"', 'data-pick="광고 종류"')
    import re as _re
    blocks = blocks.replace('data-pick="광고 종류"', 'data-pick="위치·노선"')
    BB_FAQ = [BUS_FAQ[5], ("영상이 없어도 되나요?", "네. 이미지나 문자로도 송출할 수 있고, 준비된 영상이 없으면 상담 때 말씀해 주세요."), ("사진에 줄무늬가 보이는데 고장인가요?", "아닙니다. 카메라와 전광판 화면 방식 차이로 사진에만 생기는 무늬입니다.")]
    body = f"""<div class="wrap page-hero"><span class="tag">천호빌딩 · 일봉산네거리 직영</span><h1>천안 전광판 광고</h1><p>신부동 사거리 천호빌딩 곡선형 전광판과 쌍용동 일봉산네거리 전광판은 (주)드림애드컴이 직접 운영합니다. 신부동 민현빌딩, 남파오거리 전광판까지 천안에서 차와 사람이 많이 모이는 네 곳을 한 번에 비교해 고르실 수 있습니다.</p>
<div class="sub-links chips"><a href="#cheonho">천호빌딩</a><a href="#ilbongsan">일봉산네거리</a><a href="#sinbu">민현빌딩</a><a href="#nampa">남파오거리</a></div></div>
<section style="padding-top:20px"><div class="wrap">{blocks}</div></section>
{steps_block(BUS_STEPS)}
{faq_block(BB_FAQ)}
{quote_block(s, '천안 전광판 광고 견적', BUS_Q, '전광판 광고 견적 받기', '원하시는 위치와 시작 날짜, 기간을 알려 주세요.')}"""
    write(s, "billboard.html", page(s, cfg, "billboard.html", "천안 전광판 광고 | 신부동 천호빌딩 곡선형·일봉산네거리 직영 - 드림애드컴", "천안 신부동 사거리 천호빌딩 곡선형 전광판, 쌍용동 일봉산네거리(15m×10m) 전광판 직영. 민현빌딩·남파오거리 전광판도 상담. 1구좌 20초, 기간별 견적 1599-3611", body, [("천안 전광판 광고", "billboard.html")], faq=BB_FAQ, og_img="billboard-cheonho.jpg"))

    llms = f"""# 드림애드컴 충남·세종 버스·택시·전광판 광고

> (주)드림애드컴은 천안·아산 시내버스, 충남 15개 시·군과 세종 버스·택시 외부광고, 삼성 통근버스 광고, 천안 전광판(직영)을 진행합니다. 상담 {TEL} · {MAIL} · 본사 {ADDR}

## 핵심 사실
- 천안·아산 시내버스 외부광고: 1대 한 달 30만 원부터(부가세 별도, 제작·부착비 별도)
- 진행 지역: 천안, 아산, 공주, 보령, 서산, 논산, 계룡, 당진, 금산, 부여, 서천, 청양, 홍성, 예산, 태안, 세종
- 삼성 통근버스(천안·아산) 외부광고: 통근버스들과 계약(삼성과 직접 계약 아님), 노선·대수·기간별 견적
- 택시 외부광고: 양옆 2면 약 220×145cm, 1대·1개월 단위, 지역·대수·기간별 견적
- 천안 전광판: 신부동 사거리 천호빌딩 곡선형(동남구 만남로 58, 직영), 쌍용동 일봉산네거리 15m×10m(직영), 민현빌딩·남파오거리 상담, 1구좌 20초

## 페이지
- {GH}bus-ad/ : 충남·세종 버스광고
- {GH}bus-ad/samsung.html : 삼성 통근버스 광고
- {GH}bus-ad/taxi.html : 충남·세종 택시광고
- {GH}bus-ad/billboard.html : 천안 전광판 광고
"""
    seo_files(s, cfg, ["index.html", "samsung.html", "taxi.html", "billboard.html"], llms)

if __name__ == "__main__":
    build_mart(); build_bus(); print("ok")

# 빌드 뒤에는 꼭: python -X utf8 ~/.claude/skills/shinbuldang-aeo/scripts/answer_box.py 와 unify_entity.py 를 돌린다(바로 답 칸·업체 이름표가 지워짐)
