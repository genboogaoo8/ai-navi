#!/usr/bin/env python3
"""AIつかい方ナビ static site generator (redesigned 2026-12-09: mobile-first media layout)."""
import os, re, json, html

BASE = "https://ai-navi-navy.vercel.app"
SITE = "AIつかい方ナビ"
OUT = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-12-18"
VERIFICATION_TAGS = '<meta name="google-site-verification" content="7aX5PGTdnBzfcar3EX6zoYTTGO7PbUatJPL04Cs2_Oo" />'

ADSENSE_HEAD = """<meta name="google-adsense-account" content="ca-pub-1647533670896139">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1647533670896139" crossorigin="anonymous"></script>"""

# category -> (thumb color 1, thumb color 2, short label, anchor slug)
# Thumb colors are deep enough that white text stays readable (>=4.5:1) in light and dark mode.
CAT_STYLE = {
    "ChatGPT入門": ("#1d4ed8", "#5b21b6", "ChatGPT", "chatgpt"),
    "議事録AI比較": ("#0e7490", "#1d4ed8", "議事録AI", "gijiroku"),
    "画像生成AI比較": ("#be185d", "#6d28d9", "画像生成AI", "gazou"),
    "無料AIまとめ": ("#047857", "#0e7490", "無料AI", "muryou"),
    "定番AI比較": ("#c2410c", "#be185d", "3大AI比較", "hikaku"),
    "話題のAIエージェント": ("#6d28d9", "#1d4ed8", "AIエージェント", "agent"),
    "AIスライド作成": ("#0f766e", "#1d4ed8", "AIスライド", "slide"),
    "AIライティング": ("#b45309", "#be185d", "AIライティング", "writing"),
    "AI検索": ("#155e75", "#4338ca", "AI検索", "search"),
    "AI音楽生成": ("#9333ea", "#be185d", "AI音楽", "music"),
    "AI動画生成": ("#b91c1c", "#7e22ce", "AI動画", "video"),
}
CAT_DESC = {
    "ChatGPT入門": "ChatGPTの始め方・料金プランを初心者向けに。",
    "議事録AI比較": "会議の文字起こし・議事録作成AIを料金で比較。",
    "画像生成AI比較": "画像生成AIの無料枠・料金・新機能をまとめて。",
    "無料AIまとめ": "0円でどこまでできる？無料で使えるAIの入口。",
    "定番AI比較": "ChatGPT・Claude・Geminiの違いと選び方。",
    "話題のAIエージェント": "仕事を任せられる新しいAIエージェントを解説。",
    "AIスライド作成": "テーマを入れるだけで資料のたたき台ができるAIを比較。",
    "AIライティング": "SEO記事やブログ文章を自動生成するAIライティングツールを解説。",
    "AI検索": "出典を示すAI検索・調べものツールを料金で比較。",
    "AI音楽生成": "テキストや自分の録音から曲を作る音楽生成AIを解説。",
    "AI動画生成": "テキストや画像から音声付きの動画を作る動画生成AIを解説。",
}
POPULAR = ["chatgpt-hajimekata", "muryou-ai-matome", "muse-shokai"]

# A8.net affiliate cards (codes from A8_LINKS.md). Inserted just before each article's FAQ.
A8_CARDS = {
    "gijiroku-ai-osusume": """
<div class="card aff">
<div class="aff-head"><span class="pr">PR</span><span class="aff-kind">AIボイスレコーダー</span></div>
<p class="aff-name">PLAUD NOTE（プラウドノート）</p>
<p>会議や会話を専用デバイスで録音し、アプリでAI文字起こし・要約まで行えるAIボイスレコーダーです。スマホやPCのアプリで使うNotta・Rimoに対して、「録音は専用の機器でしたい」という人向けの選択肢です。本体価格やプランの内容は公式サイトでご確認ください。</p>
<p><a class="btn" href="https://px.a8.net/svt/ejp?a8mat=4BILSQ+1OQBKI+5J4W+5YRHE" rel="nofollow sponsored noopener" target="_blank">PLAUD NOTEの公式サイトを見る</a></p>
<img border="0" width="1" height="1" src="https://www16.a8.net/0.gif?a8mat=4BILSQ+1OQBKI+5J4W+5YRHE" alt="">
</div>
""",
    "gazou-seisei-ai-hikaku": """
<div class="card aff">
<div class="aff-head"><span class="pr">PR</span><span class="aff-kind">画像の高画質化AI</span></div>
<p class="aff-name">Aiarty Image Enhancer（アイアーティ）</p>
<p>AIで画像のノイズやぼやけを補正し、解像度を上げて（アップスケールして）高画質化できる画像補正ソフトです。「生成した画像をもっと大きく・くっきりさせたい」ときの仕上げ用に向いています。料金や対応環境は公式サイトでご確認ください。</p>
<p><a class="btn" href="https://px.a8.net/svt/ejp?a8mat=4BILSQ+20MZO2+428G+HVFKY" rel="nofollow sponsored noopener" target="_blank">Aiarty Image Enhancerの公式サイトを見る</a></p>
<img border="0" width="1" height="1" src="https://www10.a8.net/0.gif?a8mat=4BILSQ+20MZO2+428G+HVFKY" alt="">
</div>
""",
    "muryou-ai-matome": """
<div class="card aff">
<div class="aff-head"><span class="pr">PR</span><span class="aff-kind">AI文章作成ツール</span></div>
<p class="aff-name">Value AI Writer（バリューAIライター）</p>
<p>キーワードなどを入力すると、SEOを意識したブログ記事をAIで作成できる記事生成ツールです。無料のAIチャットで文章作成に慣れて、「ブログ記事づくりをもっと効率化したい」と感じた人の次の一手になります。料金や無料で試せる範囲は公式サイトでご確認ください。</p>
<p><a class="btn" href="https://px.a8.net/svt/ejp?a8mat=4BILSQ+201K2A+1JUK+1HL85U" rel="nofollow sponsored noopener" target="_blank">Value AI Writerの公式サイトを見る</a></p>
<img border="0" width="1" height="1" src="https://www19.a8.net/0.gif?a8mat=4BILSQ+201K2A+1JUK+1HL85U" alt="">
</div>
""",
    "plaud-note": """
<div class="card aff">
<div class="aff-head"><span class="pr">PR</span><span class="aff-kind">AIボイスレコーダー</span></div>
<p class="aff-name">PLAUD NOTE（プラウドノート）</p>
<p>ボタン1つで録音を始められ、アプリでAI文字起こし・要約まで行えるカード型のAIボイスレコーダーです。本体購入後は無料のスタータープランから使い始められます。最新の価格やプラン内容は公式サイトでご確認ください。</p>
<p><a class="btn" href="https://px.a8.net/svt/ejp?a8mat=4BILSQ+1OQBKI+5J4W+5YRHE" rel="nofollow sponsored noopener" target="_blank">PLAUD NOTEの公式サイトを見る</a></p>
<img border="0" width="1" height="1" src="https://www16.a8.net/0.gif?a8mat=4BILSQ+1OQBKI+5J4W+5YRHE" alt="">
</div>
""",
    "aiarty-image-enhancer": """
<div class="card aff">
<div class="aff-head"><span class="pr">PR</span><span class="aff-kind">画像の高画質化AI</span></div>
<p class="aff-name">Aiarty Image Enhancer（アイアーティ）</p>
<p>低解像度・ノイズ・ぼやけのある画像をAIで補正し、最大32Kまでアップスケールできるデスクトップソフトです。買い切りのライフタイムプランがあり、無料体験から試せます。セール価格は変動するため、最新の料金は公式サイトでご確認ください。</p>
<p><a class="btn" href="https://px.a8.net/svt/ejp?a8mat=4BILSQ+20MZO2+428G+HVFKY" rel="nofollow sponsored noopener" target="_blank">Aiarty Image Enhancerの公式サイトを見る</a></p>
<img border="0" width="1" height="1" src="https://www10.a8.net/0.gif?a8mat=4BILSQ+20MZO2+428G+HVFKY" alt="">
</div>
""",
    "ai-slide-hikaku": """
<div class="card aff">
<div class="aff-head"><span class="pr">PR</span><span class="aff-kind">AI資料作成</span></div>
<p class="aff-name">イルシル</p>
<p>日本語のビジネス資料をAIが構成からデザインまで作る国産ツールです。無料プランで試してから有料プランを検討できます。</p>
<p><a class="btn" href="https://af.moshimo.com/af/c/click?a_id=5967481&p_id=5515&pc_id=15110&pl_id=71207" rel="nofollow sponsored noopener" target="_blank">イルシルの公式サイトを見る</a><img src="https://i.moshimo.com/af/i/impression?a_id=5967481&p_id=5515&pc_id=15110&pl_id=71207" width="1" height="1" style="border:none" loading="lazy" alt=""></p>
</div>
""",
}

# Moshimo affiliate (DoraVerse / イルシル) — links and impression images must stay exactly as-is.
MOSHIMO_DORAVERSE = '<a class="btn" href="https://af.moshimo.com/af/c/click?a_id=5967478&p_id=7342&pc_id=21096&pl_id=93114" rel="nofollow sponsored noopener" target="_blank">DoraVerseの公式サイトを見る</a><img src="https://i.moshimo.com/af/i/impression?a_id=5967478&p_id=7342&pc_id=21096&pl_id=93114" width="1" height="1" style="border:none" loading="lazy" alt="">'
MOSHIMO_IRUSIRU = '<a class="btn" href="https://af.moshimo.com/af/c/click?a_id=5967481&p_id=5515&pc_id=15110&pl_id=71207" rel="nofollow sponsored noopener" target="_blank">イルシルの公式サイトを見る</a><img src="https://i.moshimo.com/af/i/impression?a_id=5967481&p_id=5515&pc_id=15110&pl_id=71207" width="1" height="1" style="border:none" loading="lazy" alt="">'

CSS = """
:root{
--bg:#f6f7f9;--surface:#fff;--surface-2:#f0f4fa;--ink:#1b2430;--sub:#4a5565;--line:#e1e6ed;
--brand:#1d5fd6;--brand-ink:#163f8f;--brand-soft:#e8f0fd;--accent:#e8590c;
--btn-bg:#1d5fd6;--btn-ink:#fff;--btn-bg-h:#174bb0;
--pr-bg:#fff1dc;--pr-ink:#8a4500;--tag-bg:#eef2f8;--tag-ink:#26364d;
--th-bg:#eef3fb;--zebra:#fafbfd;--q-bg:#1d5fd6;--a-bg:#e8590c;--badge-ink:#fff;
--hero-bg:linear-gradient(160deg,#eaf1ff 0%,#f6f7f9 60%,#fdf3ea 100%);
--foot-bg:#111a27;--foot-ink:#c3ccd8;--foot-head:#fff;
--shadow:0 1px 2px rgba(16,24,40,.05),0 4px 14px rgba(16,24,40,.06);
}
@media(prefers-color-scheme:dark){:root{
--bg:#0e131a;--surface:#161d27;--surface-2:#1b2533;--ink:#e8edf3;--sub:#b6c1ce;--line:#2a3442;
--brand:#8db8ff;--brand-ink:#d3e3ff;--brand-soft:#1c2a42;--accent:#ffa45c;
--btn-bg:#8db8ff;--btn-ink:#0b1320;--btn-bg-h:#a9caff;
--pr-bg:#3b2a12;--pr-ink:#ffd59a;--tag-bg:#223044;--tag-ink:#e3ebf6;
--th-bg:#1f2b3c;--zebra:#19212c;--q-bg:#8db8ff;--a-bg:#ffa45c;--badge-ink:#0b1320;
--hero-bg:linear-gradient(160deg,#142036 0%,#0e131a 60%,#21180f 100%);
--foot-bg:#0a0e14;--foot-ink:#b6c1ce;--foot-head:#fff;
--shadow:none;
}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-padding-top:72px}
body{margin:0;font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","Yu Gothic UI",Meiryo,sans-serif;color:var(--ink);background:var(--bg);font-size:16px;line-height:1.85;-webkit-font-smoothing:antialiased;overflow-wrap:anywhere}
a{color:var(--brand)}
a:hover{text-decoration:none}
img{max-width:100%}
.container{max-width:1080px;margin:0 auto;padding:0 16px}
/* header */
.site-header{position:sticky;top:0;z-index:30;background:var(--surface);border-bottom:1px solid var(--line)}
.site-header .bar{display:flex;align-items:center;gap:12px;height:56px}
.logo{display:flex;align-items:center;gap:8px;font-weight:900;font-size:1.08rem;color:var(--ink);text-decoration:none;letter-spacing:.02em}
.logo .mark{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:9px;background:var(--btn-bg);color:var(--btn-ink);font-size:.8rem;font-weight:900}
.logo .nm{color:var(--brand)}
.gnav{display:flex;gap:6px;overflow-x:auto;padding:0 16px 10px;margin:0 -16px;scrollbar-width:none}
.gnav::-webkit-scrollbar{display:none}
.gnav a{flex:none;color:var(--tag-ink);background:var(--tag-bg);text-decoration:none;font-size:.82rem;font-weight:700;padding:5px 12px;border-radius:999px;line-height:1.5}
.gnav a:hover{background:var(--brand-soft);color:var(--brand-ink)}
/* tags */
.tag{display:inline-flex;align-items:center;gap:6px;background:var(--tag-bg);color:var(--tag-ink);font-size:.75rem;font-weight:800;border-radius:999px;padding:2px 10px;line-height:1.6;text-decoration:none}
.tag::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--c,var(--brand))}
a.tag:hover{background:var(--brand-soft);color:var(--brand-ink)}
.pr{display:inline-block;font-size:.72rem;font-weight:800;background:var(--pr-bg);color:var(--pr-ink);border-radius:6px;padding:1px 8px;line-height:1.6;letter-spacing:.04em;vertical-align:middle}
/* buttons */
.btn{display:inline-block;background:var(--btn-bg);color:var(--btn-ink);font-weight:800;text-decoration:none;padding:12px 22px;border-radius:12px;line-height:1.5;text-align:center}
.btn:hover{background:var(--btn-bg-h);color:var(--btn-ink)}
.btn.ghost{background:var(--surface);color:var(--brand-ink);border:1.5px solid var(--line)}
.btn.ghost:hover{background:var(--brand-soft)}
/* hero */
.hero{background:var(--hero-bg);border-bottom:1px solid var(--line);padding:28px 0 30px}
.hero .grid2{display:grid;gap:22px}
.hero .eyebrow{display:inline-block;font-size:.78rem;font-weight:800;color:var(--brand-ink);background:var(--brand-soft);border-radius:999px;padding:3px 12px;margin:0 0 12px}
.hero h1{font-size:1.55rem;line-height:1.5;margin:0 0 12px;font-weight:900;letter-spacing:.01em}
.hero h1 em{font-style:normal;color:var(--brand)}
.hero .lead{color:var(--sub);margin:0 0 18px;font-size:.95rem}
.hero .ctas{display:flex;gap:10px;flex-wrap:wrap}
.hero .stats{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0 0;padding:0;list-style:none}
.hero .stats li{font-size:.8rem;font-weight:700;color:var(--sub);background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:3px 12px}
.pickup{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:16px 18px;box-shadow:var(--shadow)}
.pickup h2{font-size:.95rem;margin:0 0 6px;font-weight:900}
.pickup ol{list-style:none;margin:0;padding:0;counter-reset:rk}
.pickup li{counter-increment:rk;display:flex;gap:12px;padding:10px 0;border-top:1px solid var(--line)}
.pickup li:first-child{border-top:none}
.pickup li::before{content:counter(rk);flex:none;display:grid;place-items:center;width:26px;height:26px;border-radius:8px;background:var(--btn-bg);color:var(--btn-ink);font-weight:900;font-size:.82rem;margin-top:2px}
.pickup a{color:var(--ink);font-weight:700;font-size:.92rem;line-height:1.6;text-decoration:none}
.pickup a:hover{color:var(--brand)}
/* sections */
.section{padding:30px 0 4px}
.sec-head{display:flex;align-items:baseline;justify-content:space-between;gap:10px;margin:0 0 14px;flex-wrap:wrap}
.sec-title{font-size:1.25rem;font-weight:900;margin:0;line-height:1.5;display:flex;align-items:center;gap:10px}
.sec-title::before{content:"";width:6px;height:1.2em;border-radius:3px;background:var(--c,var(--brand))}
.sec-sub{color:var(--sub);margin:0;font-size:.88rem}
.catnav{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin:0;padding:0;list-style:none}
.catnav a{display:flex;align-items:center;justify-content:space-between;gap:6px;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:10px 12px;color:var(--ink);text-decoration:none;font-weight:800;font-size:.86rem;line-height:1.45}
.catnav a span{color:var(--sub);font-weight:700;font-size:.78rem}
.catnav a:hover{border-color:var(--brand)}
/* article cards */
.cards{display:grid;gap:12px}
.acard{position:relative;display:grid;grid-template-columns:92px 1fr;gap:12px;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:12px;box-shadow:var(--shadow)}
.acard .thumb{border-radius:10px;min-height:92px;display:flex;align-items:center;justify-content:center;text-align:center;padding:8px;color:#fff;font-weight:900;font-size:.82rem;line-height:1.35}
.acard .bd{display:flex;flex-direction:column;gap:6px;min-width:0}
.acard h3{font-size:.98rem;line-height:1.55;margin:0;font-weight:800}
.acard h3 a{color:var(--ink);text-decoration:none}
.acard h3 a::after{content:"";position:absolute;inset:0;border-radius:14px}
.acard:hover h3 a{color:var(--brand)}
.acard p{display:none;color:var(--sub);font-size:.86rem;margin:0;line-height:1.7}
.acard .tag{align-self:flex-start;position:relative;z-index:1}
/* recommended services */
.svc{display:grid;gap:12px}
.svc .card{margin:0}
/* trust */
.trust{display:grid;gap:12px;margin:0;padding:0;list-style:none}
.trust li{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:16px 18px}
.trust b{display:block;font-size:.98rem;margin-bottom:4px}
.trust span{color:var(--sub);font-size:.9rem;line-height:1.75}
.disclose{color:var(--sub);font-size:.82rem;margin:18px 0 0}
/* generic card (affiliate / invite code) */
.card{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:18px 18px;margin:24px 0;box-shadow:var(--shadow)}
.card p{margin:8px 0}
.card.aff{border-top:4px solid var(--accent)}
.aff-head{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.aff-kind{font-size:.78rem;font-weight:700;color:var(--sub)}
.aff-name{font-size:1.1rem;font-weight:900;line-height:1.5}
.card .btn{width:100%}
/* footer */
footer{background:var(--foot-bg);color:var(--foot-ink);padding:34px 0 24px;margin-top:44px;font-size:.88rem}
footer a{color:var(--foot-ink)}
footer a:hover{color:var(--foot-head)}
footer .fgrid{display:grid;gap:24px}
footer b{color:var(--foot-head);font-size:.95rem}
footer ul{list-style:none;margin:8px 0 0;padding:0;line-height:2.1}
footer .copy{border-top:1px solid rgba(255,255,255,.12);margin-top:26px;padding-top:16px;font-size:.78rem}
/* article */
.crumb{font-size:.78rem;color:var(--sub);margin:14px 0 0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:4px;line-height:1.6}
.crumb li:not(:last-child)::after{content:"›";margin-left:6px;color:var(--sub)}
.crumb a{color:var(--sub)}
.crumb li:last-child{color:var(--ink);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:100%}
.article-wrap{max-width:780px;margin:0 auto;padding:0 16px}
.a-head{padding:16px 0 6px}
.a-head h1{font-size:1.4rem;line-height:1.55;margin:10px 0 12px;font-weight:900}
.a-head .lead{color:var(--sub);font-size:.93rem;margin:0}
.a-meta{display:flex;flex-wrap:wrap;gap:6px 14px;margin:12px 0 0;font-size:.8rem;color:var(--sub)}
.a-meta span::before{content:"● ";color:var(--brand);font-size:.6rem;vertical-align:middle}
.pr-note{font-size:.78rem;color:var(--sub);background:var(--surface-2);border-radius:8px;padding:6px 12px;margin:14px 0 0}
.toc{background:var(--surface);border:1px solid var(--line);border-radius:14px;margin:22px 0;padding:0}
.toc summary{cursor:pointer;font-weight:900;padding:12px 18px;list-style:none;display:flex;justify-content:space-between;align-items:center}
.toc summary::-webkit-details-marker{display:none}
.toc summary::after{content:"閉じる";font-size:.76rem;font-weight:700;color:var(--brand)}
.toc:not([open]) summary::after{content:"開く"}
.toc ol{margin:0;padding:0 18px 14px 40px;font-size:.9rem;line-height:1.7}
.toc li{padding:4px 0}
.toc a{color:var(--ink);text-decoration:none}
.toc a:hover{color:var(--brand);text-decoration:underline}
main.article{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:6px 18px 22px;margin:0 0 24px}
main.article h2{font-size:1.22rem;font-weight:900;line-height:1.55;margin:40px -18px 16px;padding:12px 18px 12px 20px;background:var(--brand-soft);color:var(--ink);border-left:5px solid var(--brand)}
main.article > h2:first-of-type{margin-top:22px}
main.article h3{font-size:1.06rem;margin:26px 0 10px;padding-bottom:6px;border-bottom:2px solid var(--line)}
main.article p{margin:14px 0}
main.article strong{background:linear-gradient(transparent 62%,var(--pr-bg) 62%);color:inherit}
main.article .card strong,main.article .qa strong{background:none}
main.article ul{padding-left:1.3em}
.table-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:18px 0;border:1px solid var(--line);border-radius:12px}
main.article table{border-collapse:collapse;width:100%;font-size:.88rem;background:var(--surface)}
main.article table.wide{min-width:620px}
main.article th,main.article td{padding:10px 12px;text-align:left;vertical-align:top;line-height:1.7;border-bottom:1px solid var(--line)}
main.article tr:last-child td{border-bottom:none}
main.article tr:first-child th{background:var(--th-bg);color:var(--ink);font-weight:800;white-space:nowrap}
main.article tr:nth-child(even) td{background:var(--zebra)}
main.article td:first-child{font-weight:700;min-width:5.5em}
main.article .price{font-size:1.35rem;font-weight:900;color:var(--ink)}
main.article .note{font-size:.8rem;color:var(--sub);line-height:1.7}
.qa{border:1px solid var(--line);border-radius:12px;margin:12px 0;overflow:hidden}
.qa .q,.qa .a{display:grid;grid-template-columns:28px 1fr;gap:10px;margin:0;padding:12px 14px}
.qa .q{font-weight:800;background:var(--surface-2)}
.qa .a{color:var(--ink)}
.qa .q > span:first-child,.qa .a > span:first-child{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;font-weight:900;font-size:.85rem;color:var(--badge-ink);background:var(--q-bg)}
.qa .a > span:first-child{background:var(--a-bg)}
.qa .t{display:block;width:auto;height:auto;border-radius:0;background:none;color:inherit;font-weight:inherit;font-size:inherit;min-width:0}
.policy{background:var(--surface-2);border-radius:12px;padding:14px 16px;font-size:.84rem;color:var(--sub);margin:22px 0 0}
.policy b{color:var(--ink)}
.related{margin:8px 0 0}
.related h2{font-size:1.15rem;font-weight:900;margin:0 0 12px;display:flex;align-items:center;gap:10px}
.related h2::before{content:"";width:6px;height:1.2em;border-radius:3px;background:var(--brand)}
@media(min-width:640px){
.catnav{grid-template-columns:repeat(3,1fr)}
.cards{grid-template-columns:repeat(2,1fr);gap:16px}
.acard{grid-template-columns:1fr;padding:0;overflow:hidden}
.acard .thumb{border-radius:0;min-height:110px;font-size:1.15rem;letter-spacing:.03em}
.acard .bd{padding:4px 16px 16px}
.acard p{display:block}
.svc{grid-template-columns:repeat(2,1fr)}
.trust{grid-template-columns:repeat(3,1fr)}
footer .fgrid{grid-template-columns:2fr 1fr 1fr}
.card .btn{width:auto}
}
@media(min-width:900px){
body{font-size:16.5px}
.hero{padding:44px 0 46px}
.hero .grid2{grid-template-columns:1.5fr 1fr;align-items:center;gap:36px}
.hero h1{font-size:2.05rem}
.cards{grid-template-columns:repeat(3,1fr)}
.gnav{margin:0 0 0 auto;padding:0;overflow:visible}
.site-header .bar{height:62px}
.a-head h1{font-size:1.75rem}
main.article{padding:10px 36px 30px}
main.article h2{margin-left:-36px;margin-right:-36px;padding-left:36px}
}
@media(max-width:899px){.site-header .bar{flex-wrap:wrap;height:auto;padding-top:10px}.gnav{width:calc(100% + 32px)}}
"""


def cat_info(cat):
    c1, c2, short, slug = CAT_STYLE.get(cat, ("#1d4ed8", "#5b21b6", cat, "other"))
    return c1, c2, short, slug


def thumb_style(cat):
    c1, c2, _, _ = cat_info(cat)
    return f"background:linear-gradient(135deg,{c1},{c2})"


def tag(cat, link=True):
    c1, _, _, slug = cat_info(cat)
    if link:
        return f'<a class="tag" style="--c:{c1}" href="/#cat-{slug}">{html.escape(cat)}</a>'
    return f'<span class="tag" style="--c:{c1}">{html.escape(cat)}</span>'


def head(title, desc, canonical, og_type, ld_blocks, og_title=None, og_desc=None):
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(b, ensure_ascii=False)}</script>' for b in ld_blocks)
    return f"""<!doctype html>
<html lang="ja"><head>
<meta charset="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/>
<meta name="color-scheme" content="light dark"/>
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)"/>
<meta name="theme-color" content="#161d27" media="(prefers-color-scheme: dark)"/>
<title>{title}</title>
{VERIFICATION_TAGS}
{ADSENSE_HEAD}
<meta name="description" content="{desc}"/>
<link rel="canonical" href="{canonical}"/>
<meta property="og:type" content="{og_type}"/><meta property="og:site_name" content="{SITE}"/>
<meta property="og:title" content="{og_title or title}"/><meta property="og:description" content="{og_desc or desc}"/>
<meta property="og:url" content="{canonical}"/>
<meta name="twitter:card" content="summary_large_image"/>
{lds}
<style>{CSS}</style></head>
<body>"""


def header():
    nav = "".join(f'<a href="/#cat-{cat_info(c)[3]}">{html.escape(cat_info(c)[2])}</a>' for c in CAT_STYLE)
    return f"""<header class="site-header"><div class="container bar"><a class="logo" href="/"><span class="mark">AI</span><span>つかい方<span class="nm">ナビ</span></span></a><nav class="gnav" aria-label="カテゴリ">{nav}<a href="/#recommend">おすすめ</a></nav></div></header>"""


def footer():
    cats = "".join(f'<li><a href="/#cat-{cat_info(c)[3]}">{html.escape(c)}</a></li>' for c in CAT_STYLE)
    pops = "".join(f'<li><a href="/articles/{a["id"]}.html">{html.escape(a["title"].split("｜")[0].split("【")[0])}</a></li>' for a in popular_articles())
    return f"""<footer><div class="container"><div class="fgrid">
<div><b>{SITE}</b><p style="margin:8px 0 0">AIツールの使い方・料金・比較を、公式サイトで確認した情報だけで初心者向けに解説するサイトです。</p><p style="margin:10px 0 0;font-size:.8rem">当サイトはアフィリエイト広告（もしもアフィリエイト・A8.net）およびGoogle AdSenseを利用しています。</p></div>
<div><b>カテゴリ</b><ul>{cats}</ul></div>
<div><b>人気の記事</b><ul>{pops}</ul></div>
</div><p class="copy">© 2026 {SITE}</p></div></footer>
</body></html>"""


try:
    from build_content import ARTICLES, RELATED
except ImportError:
    ARTICLES, RELATED = [], ""


def popular_articles():
    by_id = {a["id"]: a for a in ARTICLES}
    return [by_id[i] for i in POPULAR if i in by_id]


def card(a):
    _, _, short, _ = cat_info(a["cat"])
    return f"""<article class="acard"><div class="thumb" style="{thumb_style(a['cat'])}" aria-hidden="true">{html.escape(short)}</div><div class="bd">{tag(a['cat'])}<h3><a href="/articles/{a['id']}.html">{html.escape(a['title'])}</a></h3><p>{html.escape(a['desc'])}</p></div></article>"""


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)


def render_body(a):
    """Decorate the article body (text itself is unchanged): A8 card, h2 anchors, tables, FAQ boxes."""
    body = a["body"]
    if RELATED:
        body = body.replace(RELATED, "")
    aff = A8_CARDS.get(a["id"])
    if aff:
        marker = "<h2>よくある質問</h2>"
        body = body.replace(marker, aff + marker, 1) if marker in body else body + aff
    toc = []

    def h2(m):
        toc.append(strip_tags(m.group(1)))
        return f'<h2 id="s{len(toc)}">{m.group(1)}</h2>'
    body = re.sub(r"<h2>(.*?)</h2>", h2, body)

    def table(m):
        t = m.group(0)
        first_row = re.search(r"<tr>(.*?)</tr>", t, re.S)
        cols = first_row.group(1).count("<th") if first_row else 0
        t = t.replace("<table>", '<table class="wide">' if cols >= 4 else "<table>", 1)
        return f'<div class="table-wrap">{t}</div>'
    body = re.sub(r"<table>.*?</table>", table, body, flags=re.S)
    body = re.sub(r"<p><strong>Q\. (.*?)</strong><br>A\. (.*?)</p>",
                  r'<div class="qa"><p class="q"><span>Q</span><span class="t">\1</span></p><p class="a"><span>A</span><span class="t">\2</span></p></div>',
                  body, flags=re.S)
    return body, toc


def related_cards(a):
    same = [x for x in ARTICLES if x["id"] != a["id"] and x["cat"] == a["cat"]]
    rest = [x for x in ARTICLES if x["id"] != a["id"] and x["cat"] != a["cat"]]
    return "\n".join(card(x) for x in (same + rest)[:6])


def article_page(a, articles):
    ld = {"@context":"https://schema.org","@type":"Article","headline":a["title"],"description":a["desc"],"mainEntityOfPage":f"{BASE}/articles/{a['id']}.html","author":{"@type":"Organization","name":SITE},"publisher":{"@type":"Organization","name":SITE},"datePublished":DATE,"dateModified":DATE}
    _, _, _, slug = cat_info(a["cat"])
    crumb_ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"トップ","item":f"{BASE}/"},
        {"@type":"ListItem","position":2,"name":a["cat"],"item":f"{BASE}/#cat-{slug}"},
        {"@type":"ListItem","position":3,"name":a["title"],"item":f"{BASE}/articles/{a['id']}.html"}]}
    body, toc = render_body(a)
    has_pr = 'class="pr"' in body or "moshimo" in body or "a8mat" in body
    pr_note = '<p class="pr-note">※この記事にはプロモーション（広告）が含まれます。</p>' if has_pr else ""
    toc_html = ""
    if len(toc) >= 2:
        items = "".join(f'<li><a href="#s{i+1}">{html.escape(t)}</a></li>' for i, t in enumerate(toc))
        toc_html = f'<details class="toc" open><summary>目次</summary><ol>{items}</ol></details>'
    t = html.escape(a["title"]); d = html.escape(a["desc"])
    return head(f"{t} | {SITE}", d, f"{BASE}/articles/{a['id']}.html", "article", [ld, crumb_ld], og_title=t) + header() + f"""
<div class="article-wrap">
<ol class="crumb"><li><a href="/">トップ</a></li><li><a href="/#cat-{slug}">{html.escape(a['cat'])}</a></li><li>{t}</li></ol>
<div class="a-head">
{tag(a['cat'])}
<h1>{t}</h1>
<p class="lead">{d}</p>
<div class="a-meta"><span>{DATE} 公開</span><span>公式情報で確認済み</span></div>
{pr_note}
</div>
{toc_html}
<main class="article">
{body}
<p class="note">※料金・仕様は各公式サイトで確認した情報（{DATE}時点）です。最新情報は公式サイトをご確認ください。</p>
<div class="policy"><b>{SITE}の編集方針</b><br>料金・仕様は各ツールの公式サイトで確認できたものだけを掲載し、確認できない金額は書きません。</div>
</main>
<section class="related"><h2>あわせて読みたい</h2><div class="cards">
{related_cards(a)}
</div></section>
</div>
""" + footer()


def index_page():
    items = {"@context":"https://schema.org","@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{BASE}/articles/{a['id']}.html","name":a["title"]} for i, a in enumerate(ARTICLES)]}
    desc = f"ChatGPTなどAIツールの始め方、料金プラン、用途別のおすすめ比較を、公式情報で確認して初心者向けに分かりやすく解説するサイト「{SITE}」。"
    pickup = "".join(f'<li><a href="/articles/{a["id"]}.html">{html.escape(a["title"])}</a></li>' for a in popular_articles())
    cats_used = [c for c in CAT_STYLE if any(a["cat"] == c for a in ARTICLES)]
    catnav = "".join(f'<li><a href="#cat-{cat_info(c)[3]}">{html.escape(c)}<span>{sum(a["cat"] == c for a in ARTICLES)}本</span></a></li>' for c in cats_used)
    sections = ""
    for c in cats_used:
        c1, _, _, slug = cat_info(c)
        cards = "\n".join(card(a) for a in ARTICLES if a["cat"] == c)
        sections += f"""<section class="section" id="cat-{slug}"><div class="sec-head"><h2 class="sec-title" style="--c:{c1}">{html.escape(c)}</h2><p class="sec-sub">{html.escape(CAT_DESC.get(c, ''))}</p></div><div class="cards">
{cards}
</div></section>
"""
    return head(f"{SITE} | AIツールの使い方・料金・比較を初心者向けに解説", desc, f"{BASE}/", "website", [items],
                og_title=SITE, og_desc="AIツールの使い方・料金・比較を初心者向けに解説") + header() + f"""
<section class="hero"><div class="container grid2">
<div>
<p class="eyebrow">初心者のためのAIツールガイド</p>
<h1>AIツールの<em>「使い方・料金・選び方」</em>がぜんぶ分かる</h1>
<p class="lead">ChatGPTをはじめ、議事録AI・画像生成AIなどの始め方と料金プラン、用途別のおすすめ比較をまとめています。料金や仕様は、各公式サイトで確認した情報だけを載せています。</p>
<div class="ctas"><a class="btn" href="#articles">記事一覧を見る</a><a class="btn ghost" href="/articles/muryou-ai-matome.html">無料で使えるAIまとめ</a></div>
<ul class="stats"><li>掲載記事 {len(ARTICLES)}本</li><li>料金は公式確認済みのみ</li><li>毎朝更新</li></ul>
</div>
<div class="pickup"><h2>まず読みたい人気記事</h2><ol>{pickup}</ol></div>
</div></section>
<div class="container">
<section class="section" id="articles"><div class="sec-head"><h2 class="sec-title">カテゴリから探す</h2><p class="sec-sub">料金・無料枠・使い方を、公式情報ベースで比べられます。</p></div>
<ul class="catnav">{catnav}</ul></section>
{sections}
<section class="section" id="recommend"><div class="sec-head"><h2 class="sec-title" style="--c:var(--accent)">おすすめAIサービス <span class="pr">PR</span></h2><p class="sec-sub">記事で紹介しているジャンルと相性の良いサービスです。</p></div>
<div class="svc">
<div class="card aff"><div class="aff-head"><span class="pr">PR</span><span class="aff-kind">オールインワンAI</span></div><p class="aff-name">DoraVerse（ドラバース）</p><p>複数のAIサブスクを1つにまとめて使えるオールインワンAI。ChatGPT・Claude・Geminiなどを個別に契約する代わりに、まとめて試したい人向けです。</p><p>{MOSHIMO_DORAVERSE}</p></div>
<div class="card aff"><div class="aff-head"><span class="pr">PR</span><span class="aff-kind">AI資料作成</span></div><p class="aff-name">イルシル</p><p>AIがスライド資料を作ってくれる資料作成ツール。テーマを入力するだけで、プレゼン資料のたたき台を短時間で用意できます。</p><p>{MOSHIMO_IRUSIRU}</p></div>
</div></section>
<section class="section" id="about"><div class="sec-head"><h2 class="sec-title">このサイトの約束</h2><p class="sec-sub">安心して読んでいただくための3つのルールです。</p></div>
<ul class="trust">
<li><b>公式確認済みの情報だけ</b><span>料金・仕様は各ツールの公式サイトで確認したものだけを掲載します（確認できない金額は書きません）</span></li>
<li><b>結論から書く</b><span>「無料でどこまでできるか」「有料はいくらか」を最初に結論から書きます</span></li>
<li><b>やさしい言葉で</b><span>専門用語はできるだけ使わず、初めてAIに触る人でも読める言葉で書きます</span></li>
</ul>
<p class="disclose">※当サイトの一部の記事・枠にはアフィリエイト広告（PR）が含まれます。掲載内容は広告の有無にかかわらず、公式情報にもとづいて作成しています。</p>
</section>
</div>
""" + footer()


def main():
    os.makedirs(os.path.join(OUT, "articles"), exist_ok=True)
    for a in ARTICLES:
        with open(os.path.join(OUT, "articles", a["id"] + ".html"), "w") as f:
            f.write(article_page(a, ARTICLES))
    with open(os.path.join(OUT, "index.html"), "w") as f:
        f.write(index_page())
    urls = [f"<url><loc>{BASE}/</loc><lastmod>{DATE}</lastmod></url>"] + [f"<url><loc>{BASE}/articles/{a['id']}.html</loc><lastmod>{DATE}</lastmod></url>" for a in ARTICLES]
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")
    with open(os.path.join(OUT, "ads.txt"), "w") as f:
        f.write("google.com, pub-1647533670896139, DIRECT, f08c47fec0942fa0\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    print(f"built {len(ARTICLES)} articles")


if __name__ == "__main__":
    main()
