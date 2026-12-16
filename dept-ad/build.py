# 드림애드컴 백화점 광고(갤러리아 홍보부스·매체) 사이트 생성기
# 사용: python build.py  → index.html, cheonan.html, jinju.html, booth.html, sitemap.xml
# 사실만 넣는다. 확인 안 된 값(가격, 센터시티 부스 조건, 대전 매체)은 넣지 않는다.
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))

def IMG(f, alt, lazy=True, extra=''):
    # 실제 사진만. 가로·세로 크기를 넣어 화면이 덜컹거리지 않게 한다.
    from PIL import Image
    w, h = Image.open(os.path.join(HERE, 'img', f)).size
    return f'<img src="img/{f}" alt="{alt}" width="{w}" height="{h}"' + (' loading="lazy"' if lazy else ' fetchpriority="high"') + extra + '>'

BASE = 'https://jmy0567-sketch.github.io/dept-ad/'
TEL, TEL_LINK = '1599-3611', 'tel:15993611'
SMS = 'sms:15993611?&body=' + '%5B%EB%B0%B1%ED%99%94%EC%A0%90%20%EA%B4%91%EA%B3%A0%20%EB%AC%B8%EC%9D%98%5D%0A%EC%A7%80%EC%A0%90%3A%20%0A%EA%B4%80%EC%8B%AC%20%EB%A7%A4%EC%B2%B4%3A%20%0A%ED%9D%AC%EB%A7%9D%20%EC%8B%9C%EA%B8%B0%3A%20'
LASTMOD = '2026-12-16'
GUIDE_LASTMOD = '2026-12-16'

CSS = r"""
:root{--ink:#14213d;--ink2:#2a3555;--cream:#f7f3ec;--paper:#fffdf9;--gold:#b8925a;--gold2:#8a6a3c;--line:#e6dfd2;--muted:#6b6f7b}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:Pretendard,-apple-system,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;color:var(--ink);background:var(--paper);line-height:1.65;word-break:keep-all;padding-bottom:72px}
img{max-width:100%;height:auto;display:block}a{color:inherit}
.wrap{max-width:1080px;margin:0 auto;padding:0 18px}
header{position:sticky;top:0;z-index:20;background:rgba(255,253,249,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header .wrap{display:flex;align-items:center;gap:14px;height:60px}
.brand{text-decoration:none;font-weight:800;letter-spacing:-.02em;line-height:1.15}
.brand small{display:block;font-size:11px;font-weight:500;color:var(--muted);letter-spacing:0}
nav{margin-left:auto;display:flex;gap:4px;overflow-x:auto;scrollbar-width:none}nav::-webkit-scrollbar{display:none}
nav a{white-space:nowrap;text-decoration:none;font-size:14px;font-weight:600;padding:8px 10px;border-radius:8px}
nav a.on,nav a:hover{background:var(--cream);color:var(--gold2)}
@media(max-width:720px){header .wrap{flex-wrap:wrap;height:auto;padding-top:8px;padding-bottom:6px}nav{margin-left:0;width:100%}}
.hero{position:relative;color:#fff;background:var(--ink);overflow:hidden}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.38}
.hero .wrap{position:relative;padding:72px 18px 64px}
.eyebrow{display:inline-block;font-size:13px;font-weight:700;letter-spacing:.08em;color:var(--gold);text-transform:uppercase}
.hero h1{font-size:clamp(30px,6vw,52px);line-height:1.2;margin:10px 0 14px;letter-spacing:-.03em}
.hero h1 em{font-style:normal;color:#f3d9a8}
.hero p{font-size:17px;max-width:620px;color:#e9e6df;margin:0 0 24px}
.kw{display:block;font-size:14px;font-weight:600;color:#d8cdb8;margin-bottom:8px;letter-spacing:0}
.btns{display:flex;flex-wrap:wrap;gap:10px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;text-decoration:none;font-weight:800;padding:14px 22px;border-radius:999px;font-size:16px}
.btn.gold{background:var(--gold);color:#fff}.btn.line{border:1.5px solid rgba(255,255,255,.6);color:#fff}
.btn.ink{background:var(--ink);color:#fff}
.notice{font-size:13px;color:#cfc8ba;margin-top:22px;max-width:640px}
section{padding:64px 0}section.cream{background:var(--cream)}section.dark{background:var(--ink);color:#fff}
.head{margin-bottom:26px}.head h2{font-size:clamp(24px,4vw,34px);line-height:1.3;margin:6px 0 8px;letter-spacing:-.02em}.head p{margin:0;color:var(--muted);max-width:680px}
section.dark .head p{color:#c9c6bf}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.stat{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:16px;padding:20px}
.stat b{display:block;font-size:28px;color:#f3d9a8;letter-spacing:-.02em}.stat span{font-size:14px;color:#ddd8cd}
.src{font-size:12px;color:#a9a59c;margin-top:12px}
.split{display:grid;grid-template-columns:1.05fr 1fr;gap:34px;align-items:center}
@media(max-width:820px){.split{grid-template-columns:1fr}}
.split img,.card img,.media img{border-radius:16px;width:100%;object-fit:cover}
.checks{list-style:none;padding:0;margin:16px 0 22px}.checks li{padding:9px 0 9px 28px;position:relative;border-bottom:1px solid var(--line)}
.checks li:before{content:"";position:absolute;left:4px;top:17px;width:12px;height:7px;border-left:2.5px solid var(--gold);border-bottom:2.5px solid var(--gold);transform:rotate(-45deg)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}
.card{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none;display:flex;flex-direction:column}
.card img{border-radius:0;aspect-ratio:16/10;width:100%;object-fit:cover}
.soon-card{align-self:start;border-style:dashed}
.card .ph{aspect-ratio:16/10;background:linear-gradient(135deg,var(--ink),var(--ink2));color:#f3d9a8;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px;letter-spacing:-.02em;text-align:center;padding:12px}
.card .in{padding:18px}.card h3{margin:0 0 6px;font-size:20px}.card p{margin:0;color:var(--muted);font-size:15px}
.tag{display:inline-block;font-size:12px;font-weight:700;background:var(--cream);color:var(--gold2);border-radius:999px;padding:3px 10px;margin-bottom:8px}
.tag.soon{background:#eef0f4;color:#596079}
.media{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.mcard{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px}
.mcard img{border-radius:12px;aspect-ratio:4/3;object-fit:cover;margin-bottom:12px}
.mcard h3{margin:0 0 8px;font-size:18px}
.mcard dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:4px 12px;font-size:14px}.mcard dt{color:var(--muted)}.mcard dd{margin:0;font-weight:600}
.tbl{overflow-x:auto;border-radius:14px;border:1px solid var(--line);background:#fff}
table{border-collapse:collapse;width:100%;min-width:540px;font-size:15px}
th,td{padding:12px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
thead th{background:var(--ink);color:#fff;font-weight:700}tbody th{white-space:nowrap}
.steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px;counter-reset:s}
.step{background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px}
.step:before{counter-increment:s;content:counter(s);display:inline-flex;width:30px;height:30px;border-radius:50%;background:var(--gold);color:#fff;font-weight:800;align-items:center;justify-content:center;margin-bottom:8px}
.step h3{margin:0 0 4px;font-size:17px}.step p{margin:0;font-size:14px;color:var(--muted)}
details{background:#fff;border:1px solid var(--line);border-radius:14px;margin-bottom:10px}
summary{cursor:pointer;padding:16px 18px;font-weight:700;list-style:none}summary::-webkit-details-marker{display:none}
summary:after{content:"+";float:right;color:var(--gold);font-weight:800}details[open] summary:after{content:"−"}
details p{margin:0;padding:0 18px 16px;color:var(--ink2)}
.cta{background:var(--ink);color:#fff;border-radius:22px;padding:34px 26px;text-align:center}
.cta h2{margin:0 0 8px;font-size:clamp(24px,4vw,32px)}.cta .big{display:block;font-size:clamp(34px,8vw,52px);font-weight:900;color:#f3d9a8;text-decoration:none;margin:10px 0 16px;letter-spacing:-.02em}
.cta p{color:#cfcabe;margin:0 0 18px}
footer{background:#0e1730;color:#b9b7b0;font-size:13px;padding:34px 0 40px}
footer b{color:#fff}footer a{color:#f3d9a8}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:30;display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(255,253,249,.96);border-top:1px solid var(--line)}
.bar a{display:flex;align-items:center;justify-content:center;text-decoration:none;font-weight:800;border-radius:12px;padding:13px 6px;font-size:16px}
.bar .t{background:var(--ink);color:#fff}.bar .m{background:var(--gold);color:#fff}
@media(min-width:900px){.bar{left:auto;right:18px;bottom:18px;width:360px;border-radius:16px;border:1px solid var(--line);box-shadow:0 10px 30px rgba(0,0,0,.12)}body{padding-bottom:0}}
.crumb{font-size:13px;color:#d8cdb8;margin-bottom:6px}.crumb a{color:#d8cdb8}
.note{font-size:13px;color:var(--muted);margin-top:10px}
.hero-price{margin:0 0 16px;font-size:clamp(17px,4.6vw,22px);font-weight:800;line-height:1.45}.hero-price b{background:#f3d9a8;color:#14213d;padding:2px 8px;border-radius:6px}.hero-price small{font-size:.75em;font-weight:600;color:#e9e6df;white-space:nowrap}
.hero-price .p2{font-size:.82em;color:#f3d9a8}.hero-price .p2 small{font-size:.9em}
.btns3{display:grid;grid-template-columns:1fr 1.45fr 1fr;gap:8px;max-width:520px}.btns3 .btn{padding:13px 4px;font-size:15px;white-space:nowrap}
.shots{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:18px}
.shots figure{margin:0;position:relative;border-radius:14px;overflow:hidden;background:var(--ink)}
.shots img{width:100%;height:100%;aspect-ratio:1/1;object-fit:cover;display:block}
.shots figcaption{position:absolute;left:0;right:0;bottom:0;padding:22px 12px 10px;color:#fff;font-size:13px;line-height:1.35;background:linear-gradient(transparent,rgba(10,15,30,.82))}
.shots figcaption b{display:block;font-size:15px;color:#f3d9a8}
@media(max-width:820px){.shots{grid-template-columns:1fr 1fr;gap:8px}.shots figcaption{font-size:12px}.shots figcaption b{font-size:14px}}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:10px}.duo img{aspect-ratio:3/4;object-fit:cover;border-radius:14px;width:100%}
.hero .notice.sm{font-size:11.5px;line-height:1.5;margin-top:16px;color:#bdb6a8}
@media(max-width:560px){.hero .wrap.home{padding:34px 18px 30px}.hero .wrap.home p.lead{font-size:15px;margin-bottom:14px}}
"""

NAV = [('index.html', '홈', 'home'), ('booth.html', '홍보부스', 'booth'), ('cheonan.html', '천안 센터시티', 'cheonan'),
       ('jinju.html', '진주점', 'jinju'), ('index.html#cases', '집행 사례', 'cases'), ('index.html#contact', '문의', 'contact')]

DISCLAIMER = ('(주)드림애드컴은 갤러리아 백화점 진주점 공식 광고 대행사이며, 천안 센터시티점 광고도 집행합니다. '
              '이 사이트는 드림애드컴이 운영하며, 한화갤러리아 홈페이지가 아닙니다.')


# 12/11 은숙 씨 비용 정리 글(2b10b3f에서 booth.html에 직접 넣었던 줄을 생성기로 옮김)
BOOTH_BLOG = '<p>비용 정리 글: <a href="https://blog.naver.com/dreamadcom_/224512615254" target="_blank" rel="noopener">천안·진주 갤러리아 분양 홍보부스 10일 500만 원 조건 (2026년 12월 기준)</a></p>\n'


def page(fn, key, title, desc, img, body, faq=None, crumb=None, extra=None):
    url = BASE + ('' if fn == 'index.html' else fn)
    graph = [
        {"@type": "LocalBusiness", "@id": BASE + "#biz", "name": "주식회사 드림애드컴", "url": BASE,
         "telephone": "+82-1599-3611", "email": "ad3611@naver.com",
         "priceRange": "분양 홍보부스 10일 500만 원부터 (부가세 별도)",
         "sameAs": ["https://blog.naver.com/dreamadcom_", "https://jmy0567-sketch.github.io/dreamadcom/"],
         "address": {"@type": "PostalAddress", "streetAddress": "불당34길 3-16", "addressLocality": "천안시 서북구",
                     "addressRegion": "충청남도", "addressCountry": "KR"}},
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": title, "description": desc,
         "inLanguage": "ko-KR", "about": {"@id": BASE + "#biz"}, "primaryImageOfPage": BASE + img},
    ]
    if extra:
        graph.extend(extra)
    if crumb:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "홈", "item": BASE},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    if faq:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    nav = ''.join(f'<a href="{h}"' + (' class="on"' if k == key else '') + f'>{t}</a>' for h, t, k in NAV)
    faq_html = ''
    if faq:
        faq_html = ('<section class="cream"><div class="wrap"><div class="head"><span class="eyebrow">FAQ</span><h2>자주 묻는 질문</h2></div>'
                    + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</div></section>')
    html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#14213d">
<meta property="og:type" content="website">
<meta property="og:site_name" content="드림애드컴 백화점 광고">
<meta property="og:locale" content="ko_KR">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE + img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2314213d'/%3E%3Ctext x='32' y='44' font-size='34' font-weight='900' text-anchor='middle' font-family='Arial' fill='%23f3d9a8'%3ED%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>{CSS}</style>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<header><div class="wrap"><a class="brand" href="index.html">드림애드컴<small>백화점 홍보부스 · 광고 대행</small></a><nav aria-label="메뉴">{nav}</nav></div></header>
<main>
{body}
{faq_html}
</main>
<footer><div class="wrap">
<p><b>주식회사 드림애드컴</b> · 갤러리아 진주점 공식 광고 대행사 · 천안 센터시티점 광고 집행<br>대표전화 <a href="{TEL_LINK}">{TEL}</a> · 이메일 <a href="mailto:ad3611@naver.com">ad3611@naver.com</a><br>본사 충남 천안시 서북구 불당34길 3-16</p>
<p>{DISCLAIMER} 갤러리아는 ㈜한화갤러리아의 상표입니다. 광고·부스 문의는 백화점 매장이 아닌 드림애드컴으로 해 주세요.</p>
{BOOTH_BLOG if fn == 'booth.html' else ''}<p>LED 홍보차·전광판 차량은 <a href="https://jmy0567-sketch.github.io/dreamadcom/" target="_blank" rel="noopener">드림애드컴 LED 홍보차 홈페이지</a> · <a href="https://blog.naver.com/dreamadcom_" target="_blank" rel="noopener">네이버 블로그</a></p>
<p>© 2026 DreamAdcom</p>
</div></footer>
<div class="bar"><a class="t" href="{TEL_LINK}">전화 {TEL}</a><a class="m" href="{SMS}">문자 문의</a></div>
<script type="text/javascript" src="//wcs.pstatic.net/wcslog.js"></script>
<script type="text/javascript">if(!wcs_add) var wcs_add = {{}};wcs_add["wa"] = "88f1dc14c3c978";if(window.wcs){{wcs_do();}}</script>
<script>/* tap-count: 네이버 애널리틱스 페이지 분석에서 nt_tap=tel|sms|kakao|sms-form 주소로 집계 */(function(){{function nt(k){{try{{if(!window.wcs||typeof wcs_do!=="function")return;var u=location.href,s=location.search;history.replaceState(history.state,"",location.pathname+(s?s+"&":"?")+"nt_tap="+k+location.hash);wcs_do();history.replaceState(history.state,"",u)}}catch(e){{}}}}document.addEventListener("click",function(e){{var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;var h=a.getAttribute("href")||"";var k=/^tel:/i.test(h)?"tel":/^sms:/i.test(h)?"sms":/kakao\\.com|kakao\\.me/i.test(h)?"kakao":"";if(k)nt(k)}},true);document.addEventListener("submit",function(e){{if(e.target.classList&&e.target.classList.contains("quick-quote"))nt("sms-form")}},true)}})();</script>
</body>
</html>
"""
    open(os.path.join(HERE, fn), 'w', encoding='utf-8', newline='\n').write(html)
    return fn


CONTACT = f"""<section id="contact"><div class="wrap"><div class="cta">
<h2>원하시는 지점과 시기만 알려 주세요</h2>
<p>비어 있는 자리와 일정을 확인해 바로 안내해 드립니다.</p>
<a class="big" href="{TEL_LINK}">{TEL}</a>
<div class="btns" style="justify-content:center"><a class="btn gold" href="{TEL_LINK}">전화 상담</a><a class="btn line" href="{SMS}">문자로 문의</a></div>
<p class="notice" style="margin:18px auto 0">{DISCLAIMER}</p>
</div></div></section>"""

CASES = [
    ('더샵 천안라크원', '아파트 분양', '천안 센터시티', '1층 서편 엘리베이터홀 벽면', '3,000 × 2,000'),
    ('김이태안과', '병원', '천안 센터시티', '주차장 출구', '3,000 × 2,000'),
    ('천안자생한방병원', '병원', '천안 센터시티', '주차장 입구', '3,000 × 2,000'),
    ('삼성미라클안과의원', '병원', '천안 센터시티', '지하 2층 주차장 입구', '3,000 × 2,000'),
    ('삼성유바디외과', '병원', '천안 센터시티', '지하 1층 서편 엘리베이터홀 벽면', '3,000 × 2,000'),
    ('한화포레나 천안아산역', '아파트 분양', '천안 센터시티', '8층 분양 홍보부스 (<a href="https://blog.naver.com/dreamadcom_/224502756796" target="_blank" rel="noopener">현장 글</a>)', '부스'),
    ('신불당아트센터', '문화시설', '천안 센터시티', '1층·지하 1층 북편 엘리베이터홀 벽면 / 엘리베이터홀 디지털 포스터', '1,500 × 2,000 / 570 × 1,000'),
]
CASE_SHOTS = [
    ('cc-evhall-1f-apt.jpg', '갤러리아 센터시티 1층 엘리베이터홀 벽면에 걸린 더샵 천안라크원 분양 광고', '더샵 천안라크원', '1층 엘리베이터홀 벽면'),
    ('cc-parking-exit-eye.jpg', '갤러리아 센터시티 주차장 출구 벽면의 김이태안과 조명 광고', '김이태안과', '주차장 출구'),
    ('cc-parking-in-hanbang.jpg', '갤러리아 센터시티 주차장 입구 벽면의 천안자생한방병원 광고', '천안자생한방병원', '주차장 입구'),
    ('cc-parking-b2-eye.jpg', '갤러리아 센터시티 지하 2층 주차장 입구의 삼성미라클안과의원 광고', '삼성미라클안과의원', '지하 2층 주차장 입구'),
    ('cc-evhall-b1-clinic.jpg', '갤러리아 센터시티 지하 1층 엘리베이터홀 벽면의 삼성유바디외과 광고', '삼성유바디외과', '지하 1층 엘리베이터홀 벽면'),
    ('cc-booth-forena.jpg', '갤러리아 센터시티 8층에 차린 한화포레나 천안아산역 분양 홍보부스', '한화포레나 천안아산역', '8층 분양 홍보부스'),
    ('cc-evhall-b1-art.jpg', '갤러리아 센터시티 지하 1층 엘리베이터홀 벽면의 신불당아트센터 광고', '신불당아트센터', '지하 1층 엘리베이터홀 벽면'),
    ('cc-digital-poster.jpg', '갤러리아 센터시티 엘리베이터홀 디지털 포스터에 나온 M갤러리 초대전 광고', '신불당아트센터', '엘리베이터홀 디지털 포스터'),
]
CASE_GALLERY = ('<div class="shots">' + ''.join(
    f'<figure>{IMG(f, alt)}<figcaption><b>{n}</b>{w}</figcaption></figure>' for f, alt, n, w in CASE_SHOTS)
    + '</div><p class="note">모두 드림애드컴이 갤러리아 천안 센터시티점에 실제로 건 광고의 집행 사진입니다.</p>')
CASES_TABLE = ('<div class="tbl"><table><thead><tr><th>광고주</th><th>업종</th><th>지점</th><th>자리</th><th>크기 (mm)</th></tr></thead><tbody>'
               + ''.join(f'<tr><th>{a}</th><td>{b}</td><td>{c}</td><td>{d}</td><td>{e}</td></tr>' for a, b, c, d, e in CASES)
               + '</tbody></table></div><p class="note">광고가 걸리면 전경·근경 사진으로 집행 보고서를 드립니다. 사례별 자리·크기 정리: <a href="guide/centercity-cases.html" style="font-weight:800">센터시티 집행 사례 가이드</a></p>')

STEPS = """<div class="steps">
<div class="step"><h3>문의</h3><p>지점, 원하는 자리(부스·벽면·화면), 시기를 알려 주세요</p></div>
<div class="step"><h3>자리·일정 확인</h3><p>비어 있는 매체와 부스 일정을 확인해 제안합니다</p></div>
<div class="step"><h3>계약·디자인</h3><p>매체 크기에 맞춰 디자인하고 백화점 기준에 맞게 준비합니다</p></div>
<div class="step"><h3>게시·사진 보고</h3><p>광고가 걸리면 전경·근경 사진으로 보고드립니다</p></div>
</div>"""

# 가격은 대표님이 공개를 확정한 것만 (부가세 별도): 천안 센터시티 홍보부스 10일 500만 원(12/11),
# 천안 센터시티 와이드 컬러 1개월 150만 원(12/12), 진주 건설사(분양)용 홍보부스+세 매체 10일 500만 원, 진주 광고주용 세 매체 한 달 100만 원(11/28)
def _offer(name, price, unit, desc):
    return {"@type": "Offer", "name": name, "price": price, "priceCurrency": "KRW", "description": desc,
            "priceSpecification": {"@type": "UnitPriceSpecification", "price": price, "priceCurrency": "KRW",
                                   "unitText": unit, "valueAddedTaxIncluded": False},
            "seller": {"@id": BASE + "#biz"}}
SERVICES = [
    {"@type": "Service", "name": "갤러리아 천안 센터시티 분양 홍보부스", "serviceType": "백화점 홍보부스 대행",
     "url": BASE + "booth.html", "provider": {"@id": BASE + "#biz"}, "areaServed": "충청남도 천안시",
     "offers": _offer("천안 센터시티점 홍보부스 10일", 5000000, "10일", "부가세 별도")},
    {"@type": "Service", "name": "갤러리아 천안 센터시티 와이드 컬러 광고", "serviceType": "백화점 매체 광고 대행",
     "url": BASE + "cheonan.html", "provider": {"@id": BASE + "#biz"}, "areaServed": "충청남도 천안시",
     "offers": _offer("천안 센터시티점 와이드 컬러(조명 광고) 1개월", 1500000, "1개월", "부가세 별도")},
    {"@type": "Service", "name": "갤러리아 진주점 분양 홍보부스 + 세 매체", "serviceType": "백화점 홍보부스·매체 광고 대행",
     "url": BASE + "jinju.html", "provider": {"@id": BASE + "#biz"}, "areaServed": "경상남도 진주시",
     "offers": _offer("진주점 건설사(분양)용 홍보부스 + 서문 LED·에스컬레이터 LCD·엘리베이터 LCD 10일", 5000000, "10일", "부가세 별도")},
    {"@type": "Service", "name": "갤러리아 진주점 세 매체 광고", "serviceType": "백화점 매체 광고 대행",
     "url": BASE + "jinju.html", "provider": {"@id": BASE + "#biz"}, "areaServed": "경상남도 진주시",
     "offers": _offer("진주점 광고주용 서문 LED·에스컬레이터 LCD·엘리베이터 LCD 1개월", 1000000, "1개월", "부가세 별도")},
]

# ---------- 홈 ----------
home_faq = [
    ('백화점 홍보부스는 어떻게 빌리나요?', '원하시는 지점과 날짜를 알려 주시면 비어 있는 일정을 확인해 드립니다. 진주점은 1층 또는 12층 엘리베이터홀에서 10일 단위로 운영합니다. 천안 센터시티점 부스 조건은 상담 때 안내해 드립니다. 1599-3611'),
    ('어느 지점에서 광고할 수 있나요?', '지금은 갤러리아 천안 센터시티점과 진주점 광고를 진행합니다. 대전 타임월드점은 준비 중입니다.'),
    ('디자인도 해 주나요?', '네. 매체 크기에 맞춰 디자인부터 게시, 사진 보고까지 진행합니다.'),
    ('영상 광고도 되나요?', '매체마다 다릅니다. 진주점 LCD 화면은 이미지 광고만 됩니다. 상담 때 정확히 안내해 드립니다.'),
    ('광고비는 얼마인가요?', '천안 센터시티점 와이드 컬러(조명 광고)는 1개월 150만 원, 부가세 별도입니다. 다른 매체는 지점·자리·기간에 따라 다르니 원하시는 자리와 기간을 알려 주시면 견적을 드립니다. 1599-3611'),
]
page('index.html', 'home',
     '드림애드컴 | 갤러리아 진주점 공식 광고 대행사 · 천안 센터시티점 광고 집행',
     '분양 홍보부스부터 엘리베이터홀·주차장·디지털 포스터 광고까지. 갤러리아 진주점 공식 광고 대행사이자 천안 센터시티점 광고를 집행하는 드림애드컴이 맡습니다. 실제 집행 사례, 매체 크기, 진행 순서. 1599-3611',
     'img/booth-apt.jpg', f"""
<section class="hero">{IMG("cc-booth-forena.jpg", "갤러리아 센터시티 8층에 차린 아파트 분양 홍보부스", lazy=False)}
<div class="wrap home"><span class="eyebrow">천안 센터시티 · 진주 · 대전 준비 중</span>
<h1><span class="kw">갤러리아 백화점 홍보부스 · 백화점 광고 대행</span>견본주택 열기 전,<br><em>백화점에서 먼저 상담하세요</em></h1>
<p class="lead">백화점 안에 분양 홍보부스를 차리고, 엘리베이터홀·주차장·디지털 화면에 광고를 겁니다. 드림애드컴이 자리 확인부터 디자인, 게시, 사진 보고까지 맡습니다.</p>
<p class="hero-price"><b>분양 홍보부스 10일 500만 원</b> <small>천안 센터시티 · 부가세 별도</small><br><span class="p2">와이드 컬러 1개월 150만 원 <small>천안 센터시티 · 부가세 별도</small></span></p>
<div class="btns btns3"><a class="btn gold" href="#contact">견적 문의</a><a class="btn gold" href="{TEL_LINK}">전화 {TEL}</a><a class="btn line" href="#cases">사례 보기</a></div>
<p class="notice sm">{DISCLAIMER}</p></div></section>

<section class="dark"><div class="wrap"><div class="head"><span class="eyebrow">NUMBERS</span><h2>숫자로 보는 백화점 광고</h2></div>
<div class="stats">
<div class="stat"><b>하루 3.3만 명</b><span>천안 센터시티 주차장 출입구 이용</span></div>
<div class="stat"><b>18기</b><span>천안 센터시티 엘리베이터홀 디지털 포스터</span></div>
<div class="stat"><b>약 5만 명</b><span>진주점 정기 고객 문자(LMS) 발송</span></div>
</div><p class="src">출처: 갤러리아 센터시티·진주점 광고 매체 자료. 날짜·요일에 따라 달라질 수 있습니다.</p></div></section>

<section><div class="wrap split">
{IMG("cc-booth-forena-front.jpg", "백화점 매장 안 분양 홍보부스와 상담 테이블, 단지 조감도 화면")}
<div><span class="eyebrow">PROMOTION BOOTH</span><div class="head" style="margin-bottom:0"><h2>요즘 분양 광고는<br>백화점 홍보부스입니다</h2></div>
<ul class="checks">
<li>현수막·전단은 지나치지만, 부스는 <b>손님과 마주 앉아 상담</b>합니다</li>
<li>백화점을 찾는 <b>구매력 있는 지역 손님</b>을 매장 안에서 만납니다</li>
<li>부스와 함께 <b>엘리베이터홀·주차장 광고</b>를 묶으면 같은 손님이 여러 번 봅니다</li>
</ul><a class="btn ink" href="booth.html">홍보부스 자세히</a></div></div></section>

<section class="cream" id="branches"><div class="wrap"><div class="head"><span class="eyebrow">BRANCHES</span><h2>지점별 광고 안내</h2></div>
<div class="cards">
<a class="card" href="cheonan.html">{IMG("cc-evhall-1f-apt.jpg", "갤러리아 센터시티 엘리베이터홀 벽면에 걸린 분양 광고")}<div class="in"><span class="tag">진행 중</span><h3>천안 센터시티</h3><p>주차장 입·출구, 엘리베이터홀 벽면, 디지털 포스터 18기, 홍보부스</p></div></a>
<a class="card" href="jinju.html">{IMG("jinju-building.jpg", "갤러리아 진주점 건물")}<div class="in"><span class="tag">진행 중</span><h3>진주점</h3><p>서문 LED, 에스컬레이터 LCD 10기, 엘리베이터 LCD 4기, 고객 문자, 홍보부스</p></div></a>
<div class="card soon-card"><div class="in"><span class="tag soon">준비 중</span><h3>대전 타임월드</h3><p>매체·부스 안내를 준비하고 있습니다. 미리 문의 주시면 먼저 안내해 드립니다.</p></div></div>
</div></div></section>

<section id="cases"><div class="wrap"><div class="head"><span class="eyebrow">CASES</span><h2>드림애드컴이 진행한 광고</h2><p>병원·분양·문화시설 광고주가 갤러리아 센터시티를 선택했습니다.</p></div>{CASE_GALLERY}{CASES_TABLE}</div></section>

<section class="cream"><div class="wrap"><div class="head"><span class="eyebrow">PROCESS</span><h2>진행 순서</h2></div>{STEPS}</div></section>
{CONTACT}""", home_faq, extra=SERVICES)

# ---------- 홍보부스 ----------
booth_faq = [
    ('부스는 며칠 단위로 빌리나요?', '진주점은 10일 단위로 운영합니다. 천안 센터시티점 홍보부스 가격은 열흘(10일) 기준으로 안내해 드립니다.'),
    ('부스 위치는 어디인가요?', '진주점은 1층 또는 12층 엘리베이터홀입니다. 천안 센터시티점 위치는 상담 때 비어 있는 자리를 확인해 안내해 드립니다.'),
    ('분양 말고 다른 업종도 되나요?', '병원·뷰티·지역 브랜드 등도 상담해 드립니다. 백화점 기준에 따라 가능 여부를 먼저 확인해 드립니다.'),
    ('부스와 광고를 같이 할 수 있나요?', '네. 부스와 엘리베이터홀 벽면·디지털 포스터·주차장 광고를 함께 하면 같은 손님에게 여러 번 보입니다.'),
    ('갤러리아 분양 홍보부스 비용은 얼마인가요?', '천안 센터시티점 홍보부스는 열흘(10일) 500만 원(부가세 별도)입니다. 진주점은 건설사(분양)용으로 홍보부스와 세 매체(서문 LED·에스컬레이터 LCD·엘리베이터 LCD)를 묶어 10일 기준 500만 원(부가세 별도)이고, 광고주용으로 세 매체만 하시면 한 달 100만 원(부가세 별도)입니다. 원하시는 지점과 시작일을 알려 주시면 비어 있는 자리를 확인해 드립니다. 1599-3611'),
    ('홍보부스 견적을 받을 때 무엇을 알려 드리면 되나요?', '지점(천안 센터시티·진주), 시작일과 기간(진주점은 10일 단위), 원하시는 부스 위치, 함께 할 매체(엘리베이터홀 벽면·디지털 포스터·주차장 입·출구)를 알려 주세요. 견적에 들어가는 항목과 따로 드는 비용은 계약 전에 함께 확인해 드립니다.'),
    ('갤러리아 백화점 광고 비용은 무엇에 따라 달라지나요?', '지점, 매체 종류(홍보부스·엘리베이터홀 벽면·디지털 포스터·주차장 입·출구·LCD 화면), 위치, 기간에 따라 달라집니다. 드림애드컴은 자리·일정 확인부터 매체 크기에 맞춘 디자인, 게시, 사진 보고까지 맡습니다. 1599-3611'),
]
page('booth.html', 'booth',
     '백화점 홍보부스 · 분양 홍보부스 대행 | 갤러리아 천안 센터시티·진주 · 드림애드컴',
     '견본주택 열기 전, 백화점에서 먼저 상담하세요. 갤러리아 진주점 1층·12층 엘리베이터홀 10일 단위 홍보부스, 천안 센터시티 홍보부스 상담. 엘리베이터홀·주차장 광고와 함께. 1599-3611',
     'img/booth-apt.jpg', f"""
<section class="hero">{IMG("cc-booth-forena-2.jpg", "백화점 매장 안에 차린 분양 홍보부스", lazy=False)}
<div class="wrap"><div class="crumb"><a href="index.html">홈</a> / 홍보부스</div><span class="eyebrow">PROMOTION BOOTH</span>
<h1><span class="kw">백화점 홍보부스 · 분양 홍보부스</span>손님이 오는 곳에<br><em>상담 테이블을 놓습니다</em></h1>
<p>아파트 분양 홍보에서 요즘 가장 많이 찾는 방법입니다. 백화점 엘리베이터홀 앞에서 지역 손님과 직접 상담합니다.</p>
<div class="btns"><a class="btn gold" href="{TEL_LINK}">부스 일정 문의 {TEL}</a></div></div></section>

<section><div class="wrap split"><div class="duo">{IMG("cc-booth-forena-front.jpg", "분양 홍보부스의 상담 테이블과 단지 조감도 화면")}{IMG("booth-apt.jpg", "엘리베이터홀 앞 분양 홍보부스와 안내 배너")}</div>
<div><div class="head" style="margin-bottom:0"><span class="eyebrow">WHY</span><h2>왜 백화점 부스일까요</h2></div>
<ul class="checks">
<li>견본주택 오픈 전부터 <b>관심 고객 상담</b>을 받을 수 있습니다</li>
<li>백화점에 오는 <b>지역 손님</b>을 매장 안에서 만납니다</li>
<li>현수막·전단과 달리 <b>마주 앉아 설명</b>합니다</li>
<li>엘리베이터홀·주차장 광고와 묶으면 <b>부스까지 안내</b>가 이어집니다</li>
</ul></div></div></section>

<section class="cream"><div class="wrap"><div class="head"><span class="eyebrow">BY BRANCH</span><h2>지점별 홍보부스</h2></div>
<div class="tbl"><table><thead><tr><th>지점</th><th>위치</th><th>기간 단위</th><th>함께 쓰면 좋은 매체</th></tr></thead><tbody>
<tr><th>진주점</th><td>1층 또는 12층 엘리베이터홀</td><td>10일 단위</td><td>서문 LED, 에스컬레이터 LCD, 엘리베이터 LCD, 고객 문자</td></tr>
<tr><th>천안 센터시티</th><td>상담 때 안내</td><td>상담 때 안내</td><td>엘리베이터홀 벽면, 디지털 포스터 18기, 주차장 입·출구</td></tr>
<tr><th>대전 타임월드</th><td colspan="3">준비 중 · 미리 문의 주시면 먼저 안내해 드립니다</td></tr>
</tbody></table></div></div></section>

<section><div class="wrap"><div class="head"><span class="eyebrow">FOR</span><h2>이런 곳이 씁니다</h2></div>
<div class="cards">
<div class="card"><div class="in"><h3>아파트 분양</h3><p>견본주택 오픈 전후 관심 고객 상담·방문 예약</p></div></div>
<div class="card"><div class="in"><h3>병원·의원</h3><p>상담 → 진료 예약으로 이어지는 지역 병원 홍보</p></div></div>
<div class="card"><div class="in"><h3>뷰티·지역 브랜드</h3><p>백화점 손님층과 잘 맞는 업종의 체험·상담</p></div></div>
</div></div></section>

<section class="cream"><div class="wrap"><div class="head"><span class="eyebrow">PROCESS</span><h2>진행 순서</h2></div>{STEPS}</div></section>
{CONTACT}""", booth_faq, '홍보부스')

# ---------- 천안 ----------
cheonan_faq = [
    ('천안 센터시티점 광고비는 얼마인가요?', '와이드 컬러(조명 광고)는 1개월 150만 원, 분양 홍보부스는 열흘(10일) 500만 원입니다. 모두 부가세 별도입니다. 다른 자리는 위치·기간에 따라 견적을 드립니다. 1599-3611'),
    ('천안 센터시티점에는 어떤 광고 자리가 있나요?', '주차장 입구·출구(3,000×2,000mm), 엘리베이터홀 벽면(3,000×2,000 / 1,500×2,000mm), 엘리베이터홀 디지털 포스터 18기(570×1,000mm), 홍보부스가 있습니다.'),
    ('어떤 업종이 많이 하나요?', '안과·한방병원·외과 같은 병원과 아파트 분양, 문화시설 광고를 진행했습니다.'),
    ('광고가 걸린 걸 어떻게 확인하나요?', '게시 후 전경·근경 사진으로 집행 보고서를 드립니다.'),
]
page('cheonan.html', 'cheonan',
     '갤러리아 센터시티 광고 · 천안 백화점 홍보부스 | 드림애드컴',
     '천안 불당동 갤러리아 센터시티 광고: 주차장 출입구 하루 3.3만 명, 엘리베이터홀 디지털 포스터 18기, 주차장·엘리베이터홀 벽면, 분양 홍보부스. 더샵 천안라크원·김이태안과 등 집행 사례. 1599-3611',
     'img/booth-apt.jpg', f"""
<section class="hero">{IMG("cc-booth-forena.jpg", "갤러리아 센터시티 8층 매장 통로에 차린 분양 홍보부스", lazy=False)}
<div class="wrap"><div class="crumb"><a href="index.html">홈</a> / 천안 센터시티</div><span class="eyebrow">CHEONAN CENTERCITY</span>
<h1><span class="kw">갤러리아 센터시티 광고 · 천안 백화점 광고</span>주차장부터 엘리베이터홀까지,<br><em>손님 동선마다 광고</em></h1>
<p>천안 불당동 생활권 한가운데 백화점입니다. 차로 들어오는 순간부터 엘리베이터를 기다리는 시간까지 광고가 보입니다.</p>
<p class="hero-price"><b>와이드 컬러 1개월 150만 원</b> <small>부가세 별도</small><br><span class="p2">분양 홍보부스 10일 500만 원 <small>부가세 별도</small></span></p>
<div class="btns"><a class="btn gold" href="{TEL_LINK}">센터시티 광고 문의 {TEL}</a></div></div></section>

<section class="dark"><div class="wrap"><div class="head"><span class="eyebrow">NUMBERS</span><h2>센터시티 숫자</h2></div>
<div class="stats">
<div class="stat"><b>하루 3.3만 명</b><span>주차장 출입구 이용</span></div>
<div class="stat"><b>평균 42분</b><span>지하 1층 엘리베이터홀 머무는 시간</span></div>
<div class="stat"><b>18기</b><span>엘리베이터홀 디지털 포스터</span></div>
<div class="stat"><b>4.2회</b><span>1층 명품관 엘리베이터홀 1인당 노출</span></div>
</div><p class="src">출처: 갤러리아 센터시티 광고 매체 자료. 날짜·요일에 따라 달라질 수 있습니다.</p></div></section>

<section><div class="wrap"><div class="head"><span class="eyebrow">MEDIA</span><h2>광고 자리</h2></div>
<div class="media">
<div class="mcard">{IMG("cc-parking-exit-eye.jpg", "센터시티 주차장 출구 벽면 조명 광고")}<h3>주차장 입구·출구</h3><dl><dt>크기</dt><dd>3,000 × 2,000mm</dd><dt>위치</dt><dd>주차장 입구·출구, 지하 2층 주차장 입구</dd><dt>특징</dt><dd>차로 오는 손님 정면</dd></dl></div>
<div class="mcard">{IMG("cc-evhall-1f-apt.jpg", "센터시티 1층 엘리베이터홀 벽면 조명 광고")}<h3>엘리베이터홀 벽면</h3><dl><dt>크기</dt><dd>3,000 × 2,000 / 1,500 × 2,000mm</dd><dt>위치</dt><dd>1층·지하 1층 엘리베이터홀</dd><dt>특징</dt><dd>기다리는 동안 눈앞에</dd></dl></div>
<div class="mcard">{IMG("cc-digital-poster.jpg", "센터시티 엘리베이터홀 디지털 포스터")}<h3>디지털 포스터</h3><dl><dt>크기</dt><dd>570 × 1,000mm</dd><dt>수량</dt><dd>18기</dd><dt>위치</dt><dd>엘리베이터홀</dd></dl></div>
<div class="mcard">{IMG("cc-booth-forena-front.jpg", "센터시티 8층 분양 홍보부스 정면")}<h3>홍보부스</h3><dl><dt>용도</dt><dd>분양·병원 상담</dd><dt>위치·기간</dt><dd>상담 때 안내</dd></dl></div>
</div><p class="note">사진은 드림애드컴이 센터시티에 실제로 건 광고입니다.</p></div></section>

<section class="cream"><div class="wrap"><div class="head"><span class="eyebrow">CASES</span><h2>센터시티 집행 사례</h2><p>광고가 걸린 실제 모습입니다.</p></div>{CASE_GALLERY}{CASES_TABLE}</div></section>
{CONTACT}""", cheonan_faq, '천안 센터시티', extra=SERVICES[:2])

# ---------- 진주 ----------
jinju_faq = [
    ('진주점 홍보부스는 어디에 있나요?', '1층 또는 12층 엘리베이터홀에서 10일 단위로 운영합니다.'),
    ('진주점 LCD에 영상을 틀 수 있나요?', '에스컬레이터·엘리베이터 LCD는 이미지 광고만 됩니다.'),
    ('고객 문자 광고는 어떻게 나가나요?', '백화점 정기 고객 약 5만 명에게 매주 금요일 나가는 문자 하단에 광고가 들어갑니다.'),
]
page('jinju.html', 'jinju',
     '갤러리아 진주점 광고 · 진주 백화점 홍보부스 | 드림애드컴',
     '갤러리아 진주점 광고: 1층·12층 엘리베이터홀 홍보부스(10일 단위), 서문 출입구 LED 1,500×2,400, 에스컬레이터 LCD 10기, 엘리베이터 LCD 4기, 정기 고객 문자 약 5만 명. 1599-3611',
     'img/jinju-building.jpg', f"""
<section class="hero">{IMG("jinju-building.jpg", "갤러리아 진주점 건물", lazy=False)}
<div class="wrap"><div class="crumb"><a href="index.html">홈</a> / 진주점</div><span class="eyebrow">JINJU</span>
<h1><span class="kw">갤러리아 진주점 광고 · 진주 백화점 홍보부스</span>정문 LED부터 고객 문자까지,<br><em>한 번에</em></h1>
<p>서부 경남의 백화점. 출입구 LED, 에스컬레이터·엘리베이터 화면, 정기 고객 문자, 홍보부스를 함께 진행할 수 있습니다.</p>
<div class="btns"><a class="btn gold" href="{TEL_LINK}">진주점 광고 문의 {TEL}</a></div></div></section>

<section><div class="wrap"><div class="head"><span class="eyebrow">MEDIA</span><h2>광고 자리</h2></div>
<div class="media">
<div class="mcard">{IMG("cc-booth-forena-front.jpg", "드림애드컴이 백화점에 차린 분양 홍보부스")}<h3>홍보부스</h3><dl><dt>위치</dt><dd>1층 또는 12층 엘리베이터홀</dd><dt>기간</dt><dd>10일 단위</dd></dl></div>
<div class="mcard">{IMG("jinju-west-led.jpg", "진주점 서문 출입구 LED")}<h3>서문 출입구 LED</h3><dl><dt>크기</dt><dd>1,500 × 2,400mm · 1기</dd><dt>기간</dt><dd>1개월 기준</dd><dt>송출</dt><dd>1구좌 10초</dd></dl></div>
<div class="mcard">{IMG("wall-lcd.jpg", "에스컬레이터 LCD 포스터")}<h3>에스컬레이터 LCD</h3><dl><dt>크기</dt><dd>900 × 500mm</dd><dt>수량</dt><dd>10기 · 모두 같은 광고</dd><dt>기간</dt><dd>1개월 기준 · 이미지</dd></dl></div>
<div class="mcard">{IMG("ev-lcd.jpg", "엘리베이터 안 LCD")}<h3>엘리베이터 LCD</h3><dl><dt>크기</dt><dd>300 × 540mm</dd><dt>수량</dt><dd>4기 (1~4호기)</dd><dt>기간</dt><dd>1개월 기준 · 이미지</dd></dl></div>
<div class="mcard">{IMG("lms-phone.jpg", "휴대폰으로 받는 백화점 문자")}<h3>고객 문자 (LMS)</h3><dl><dt>대상</dt><dd>정기 고객 약 5만 명</dd><dt>발송</dt><dd>매주 금요일 백화점 문자 하단</dd></dl></div>
</div><p class="note">출처: 갤러리아 진주점 광고 제안서. LED·LCD 사진은 진주점 제안서 사진, 홍보부스 사진은 드림애드컴이 천안 센터시티점에 차린 부스, 문자 사진은 예시입니다.</p></div></section>

<section class="cream"><div class="wrap"><div class="head"><span class="eyebrow">FOR</span><h2>진주점이 잘 맞는 광고주</h2></div>
<div class="cards">
<div class="card"><div class="in"><h3>병원·의원</h3><p>부스 상담 → 진료 예약 → 내원으로</p></div></div>
<div class="card"><div class="in"><h3>뷰티·피부</h3><p>백화점 손님층과 잘 맞는 업종</p></div></div>
<div class="card"><div class="in"><h3>아파트 분양</h3><p>부스 + LED + 고객 문자로 지역에 한 번에</p></div></div>
</div></div></section>
{CONTACT}""", jinju_faq, '진주점')

# ---------- sitemap ----------
urls = ['', 'booth.html', 'cheonan.html', 'jinju.html']
GUIDE_URLS = ['guide/', 'guide/centercity-cases.html']  # 가이드 글(guide/ 폴더, 따로 작성) — 날짜는 GUIDE_LASTMOD
open(os.path.join(HERE, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{LASTMOD}</lastmod></url>\n' for u in urls)
    + ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{GUIDE_LASTMOD}</lastmod></url>\n' for u in GUIDE_URLS) + '</urlset>\n')
print('built', urls)
