# -*- coding: utf-8 -*-
"""AIつかい方ナビ 初期記事5本。料金・仕様は FACTS.md で公式確認済みのものだけを記載。
JPY未確認の海外ツールはUSD表記とし、日本円価格は公式未公表と明記する。"""

RELATED = """
<h2>あわせて読みたい</h2>
<ul>
<li><a href="/articles/chatgpt-hajimekata.html">ChatGPTの始め方と料金プラン【2026年版】｜無料・Go月8ドル・Plus月20ドルの違い</a></li>
<li><a href="/articles/gijiroku-ai-osusume.html">議事録AIおすすめ比較｜NottaとRimoの料金・無料プラン</a></li>
<li><a href="/articles/gazou-seisei-ai-hikaku.html">画像生成AIおすすめ比較｜料金・無料枠・商用利用で比べる</a></li>
<li><a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ｜0円でできること・できないこと</a></li>
<li><a href="/articles/muse-shokai.html">Museとは？ChatGPTとの違い・始め方と招待コード【2026年版】</a></li>
<li><a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較｜料金と違い、おすすめはどれ？</a></li>
<li><a href="/articles/chatgpt-dots-dotmail.html">ChatGPTの新機能dotsとは？使い方・料金とDotmail</a></li>
<li><a href="/articles/nano-banana-3.html">Nano Banana 3とは？使い方と無料で使える場所</a></li>
</ul>"""

ARTICLES = [
{
"id": "chatgpt-hajimekata",
"cat": "ChatGPT入門",
"title": "ChatGPTの始め方と料金プラン【2026年版】｜無料・Go月8ドル・Plus月20ドルの違い",
"desc": "ChatGPTの始め方を3ステップで解説。料金は無料プラン、Go月8ドル、Plus月20ドル、Pro月100ドル〜の違いを公式情報の表で比較。日本円価格の注意点と、初心者が最初に選ぶべきプランも分かります。",
"body": """
<p>「ChatGPTを使ってみたいけど、料金がいくらかかるのか分からない」という人向けに、<strong>始め方と料金プランを最初に結論から</strong>まとめます。料金はすべてOpenAI公式情報（2026年12月8日確認）です。</p>
<h2>結論：ChatGPTの料金はいくら？</h2>
<table>
<tr><th>プラン</th><th>料金</th><th>こんな人向け</th></tr>
<tr><td>Free（無料）</td><td>0ドル</td><td>まず試したい人。テキストチャットは使え、画像作成やファイル添付は制限付き</td></tr>
<tr><td>Go</td><td>月8ドル（米国価格）</td><td>無料版よりメッセージ・アップロード・画像作成の枠を広げたい人</td></tr>
<tr><td>Plus</td><td>月20ドル</td><td>仕事で毎日使う人。高度な推論モデル、Projects、カスタムGPT、Deep Researchの拡大枠が使える</td></tr>
<tr><td>Pro</td><td>月100ドル／200ドル／500ドルの3階層</td><td>最も高い性能と最大の利用枠が必要なヘビーユーザー向け。画像作成は無制限・高速（制限あり）</td></tr>
<tr><td>Business（旧Team）</td><td>Standard席 月25ドル／人（月払い）、年払いなら月20ドル／人相当</td><td>チームで使う法人・グループ向け。共有ワークスペース付き</td></tr>
</table>
<p class="note">※日本円での価格は公式には公表を確認できていません。実際の請求額は申し込み画面やアプリ内表示でご確認ください（円換算は公式未公表です）。</p>
<h2>ChatGPTの始め方（3ステップ）</h2>
<p>1. 公式サイト（chatgpt.com）または公式アプリを開く<br>2. メールアドレス等でアカウントを作成する<br>3. ログインしたら、画面下の入力欄に質問を打つだけ。無料プランのまま始められます。有料プランへの変更は設定画面のプラン画面から行います。</p>
<h2>無料プランとPlus（月20ドル）の違いは？</h2>
<p>無料プランでも文章の作成・要約・相談は十分こなせます。Plusとの主な違いは、高度な推論モデルの利用、ファイル添付や画像作成などの利用枠、Deep ResearchやカスタムGPTといった機能の広さです。「週に数回、調べものや文章作りに使う」程度なら無料からで十分、「毎日仕事で使う」ならPlusを検討するのが目安です。</p>
<p>2026年12月に発表された最新モデルについては、<a href="/articles/gpt-6-3-astra.html">GPT-6.3 Astraとは？利用枠3倍・動画と音声を直接理解する新モデル</a>で解説しています（Plus以上のプランへ順次提供）。</p>
<h2>どのプランを選べばいい？</h2>
<p>迷ったら、まず無料プランで1週間使ってみてください。物足りなさを感じたら、軽く枠を広げるGo（月8ドル）、本格的に使うならPlus（月20ドル）が候補です。Proは月100ドル〜と高額なので、初心者がいきなり選ぶ必要はありません。</p>
<p>月8ドルのGoで何が増えるのか、Plusとどう違うのかは、<a href="/articles/chatgpt-go.html">ChatGPT Goとは？月8ドルのプランとPlusの違い</a>の記事でくわしく解説しています。</p>
<h2>よくある質問</h2>
<p><strong>Q. ChatGPTは無料で使えますか？</strong><br>A. はい。無料プラン（0ドル）でテキストチャットが使えます。画像作成やファイル添付など一部の機能は制限付きです。</p>
<p><strong>Q. ChatGPT Plusの料金はいくらですか？</strong><br>A. 月20ドルです（公式価格）。日本円の公式価格は公表を確認できていないため、申し込み画面の表示をご確認ください。</p>
<p><strong>Q. ChatGPTの支払い方法と解約はどうなりますか？</strong><br>A. 申し込みは公式サイト／公式アプリから行います。解約やプラン変更も同じアカウント設定から行う形が基本ですが、手順の詳細は公式ヘルプで最新情報をご確認ください。</p>
""" + RELATED,
},
{
"id": "gijiroku-ai-osusume",
"cat": "議事録AI比較",
"title": "議事録AIおすすめ比較【2026年版】｜Notta月1,980円とRimo月1,650円、無料プランはどっち？",
"desc": "議事録AI・文字起こしAIのおすすめを料金で比較。Nottaは無料プラン（月120分）とプレミアム月1,980円、Rimoは月1,650円〜。公式で料金を確認できた2サービスだけを、無料枠・月額・向いている人で比べます。",
"body": """
<p>会議の録音を自動で文字起こしして議事録を作る「議事録AI」。この記事では、<strong>公式サイトで料金を確認できたサービスだけ</strong>を比較します（料金未公開のサービスは、確認できないため載せていません）。</p>
<h2>結論：議事録AIの料金比較表</h2>
<table>
<tr><th>サービス</th><th>無料プラン</th><th>有料プラン（税込・公式確認）</th></tr>
<tr><td>Notta</td><td>あり。月120分まで、1回あたり3分まで、AI要約は月10回まで</td><td>プレミアム 月1,980円（年払い総額14,220円＝月1,185円相当、月1,800分・1回5時間まで）／ビジネス 月4,180円／アカウント（文字起こし無制限）</td></tr>
<tr><td>Rimo</td><td>公式の料金表で確認できた範囲では有料プランが中心</td><td>文字起こし 月1,650円／プロ 月4,950円／チーム 月6,600円／アカウント（いずれも年払い割引あり）</td></tr>
</table>
<h2>Nottaはこんな人におすすめ</h2>
<p>まず無料で試したい人。無料プランは月120分・1回3分までと短いものの、使い勝手を確かめるには十分です。会議が多い人はプレミアム（月1,980円、月1,800分）が現実的な選択肢になります。</p>
<h2>Rimoはこんな人におすすめ</h2>
<p>日本語の文字起こしを仕事でしっかり使いたい人。最安プランは月1,650円で、チーム利用向けのプラン（月6,600円／アカウント）も用意されています。</p>
<h2>議事録AIの選び方（3つのポイント）</h2>
<p>1. <strong>無料枠の長さ</strong>：1回あたりの上限（Notta無料は3分）に注意。短い会議向きか、長い会議もいけるかで選びます。<br>2. <strong>月の合計時間</strong>：自分の会議時間の合計と、プランの月間上限を比べます。<br>3. <strong>要約・議事録化の機能</strong>：文字起こしだけでなく、要約まで自動で欲しいかを確認します。</p>
<p>アプリではなく専用のデバイスで録音したい人は、AIボイスレコーダーの<a href="/articles/plaud-note.html">PLAUD NOTEの使い方・料金を解説した記事</a>も参考にしてください。</p>
<h2>よくある質問</h2>
<p><strong>Q. 議事録AIは無料で使えますか？</strong><br>A. Nottaには無料プランがあり、月120分・1回3分まで文字起こしできます。まず無料で試してから有料プランを検討できます。</p>
<p><strong>Q. Nottaの料金はいくらですか？</strong><br>A. プレミアムが月1,980円（年払いなら総額14,220円で月1,185円相当）、ビジネスが月4,180円／アカウントです（公式確認・税込）。</p>
<p><strong>Q. Zoomや対面の会議でも使えますか？</strong><br>A. 録音データやオンライン会議と連携して文字起こしする使い方が基本です。対応する会議ツールや連携方法は、各公式サイトの最新情報をご確認ください。</p>
""" + RELATED,
},
{
"id": "gazou-seisei-ai-hikaku",
"cat": "画像生成AI比較",
"title": "画像生成AIおすすめ比較【2026年版】｜Midjourney月10ドル〜、無料で使えるのはどれ？",
"desc": "画像生成AIの料金を公式情報で比較。Midjourneyは月10ドル〜で無料プランなし、Adobe Fireflyは無料枠と月9.99ドル〜、Stable Diffusionは条件付きで無料。ChatGPTの画像作成とGeminiのNano Bananaも含め、初心者向けに選び方を解説。",
"body": """
<p>「画像生成AIを使いたいけど、無料で使えるのはどれ？」という疑問に、<strong>公式で確認できた料金だけ</strong>で答えます。</p>
<h2>結論：画像生成AIの料金・無料枠の比較表</h2>
<table>
<tr><th>サービス</th><th>無料</th><th>有料プラン（公式確認）</th></tr>
<tr><td>Midjourney</td><td>無料プランなし</td><td>Basic 月10ドル／Standard 月30ドル／Pro 月60ドル／Mega 月120ドル（年払いで割引あり）</td></tr>
<tr><td>Adobe Firefly</td><td>あり（無料の生成枠）</td><td>Standard 月9.99ドル（2,000クレジット）／Pro 月19.99ドル／Pro Plus 月49.99ドル／Premium 月199.99ドル</td></tr>
<tr><td>Stable Diffusion</td><td>条件付きで無料</td><td>Community Licenseにより、年間売上100万ドル未満の個人・事業者は無料で利用可。それ以上はEnterprise（個別）</td></tr>
<tr><td>ChatGPTの画像作成</td><td>無料プランでも制限付きで利用可</td><td>単体の料金はなし。ChatGPTの各プラン（無料／Go月8ドル／Plus月20ドル等）に含まれ、プランで枠が変わる</td></tr>
<tr><td>Gemini（Nano Banana）</td><td>Geminiアプリ内で利用</td><td>単体の料金はなし。Geminiのプランに含まれる形で、無料枠の固定枚数は公式未公表</td></tr>
</table>
<p class="note">※日本円価格は公式未公表のものが多いため、ドル表記のまま載せています。申し込み画面の表示をご確認ください。</p>
<h2>初心者におすすめの選び方</h2>
<p><strong>まず無料で試したい</strong>なら、ChatGPTの画像作成（無料プランで制限付き）かAdobe Fireflyの無料枠が入り口です。<strong>高品質なイラスト・写真風画像を量産したい</strong>ならMidjourney（月10ドル〜）。<strong>自分のパソコンで自由に使いたい・商用ルールを自分で管理したい</strong>ならStable Diffusionが候補ですが、導入の手間は他より大きめです。</p>
<p>生成した画像やスマホ写真を大きく・くっきり仕上げたい人は、画像高画質化AIの<a href="/articles/aiarty-image-enhancer.html">Aiarty Image Enhancerの使い方・料金を解説した記事</a>も参考にしてください。</p>
<h2>商用利用で気をつけること</h2>
<p>作った画像を仕事や販売に使う場合は、各サービスの利用規約とプラン条件を必ず公式で確認してください。Stable Diffusionはライセンス条件（年間売上の条件など）があり、他サービスもプランによって条件が異なります。この記事では断定せず、公式確認をお願いしています。</p>
<h2>よくある質問</h2>
<p><strong>Q. 画像生成AIで完全無料のものはありますか？</strong><br>A. Adobe Fireflyには無料の生成枠があり、ChatGPTの画像作成も無料プランで制限付きで使えます。Stable Diffusionはライセンス条件を満たせば無料です。Midjourneyには無料プランがありません。</p>
<p><strong>Q. Midjourneyの料金はいくらですか？</strong><br>A. Basic月10ドル、Standard月30ドル、Pro月60ドル、Mega月120ドルです（公式確認）。</p>
<p><strong>Q. 初心者はどれから始めるのがおすすめですか？</strong><br>A. 登録してすぐ試せるChatGPTの画像作成かFireflyの無料枠から始め、物足りなくなったらMidjourneyを検討する流れが無理がありません。</p>
""" + RELATED,
},
{
"id": "muryou-ai-matome",
"cat": "無料AIまとめ",
"title": "無料で使えるAIツールまとめ【2026年版】｜ChatGPT・Claude・Geminiは0円でどこまでできる？",
"desc": "無料で使えるAIツールをジャンル別にまとめました。ChatGPT・Claude・Geminiの無料プランでできること、議事録AIのNotta無料枠（月120分）、画像生成の無料枠まで、公式確認済みの情報だけで解説します。",
"body": """
<p>「AIを試したいけど、お金はかけたくない」——大丈夫です。主要なAIツールには無料プランがあり、<strong>料金0円でも文章作成・相談・要約の入口は十分に体験できます</strong>。この記事は公式で確認できた無料枠だけをまとめています。</p>
<h2>結論：無料で使える代表的なAIツール</h2>
<table>
<tr><th>ジャンル</th><th>ツール</th><th>無料でできること（公式確認）</th></tr>
<tr><td>文章・相談</td><td>ChatGPT 無料プラン</td><td>テキストチャット。画像作成・ファイル添付・音声などは制限付き</td></tr>
<tr><td>文章・相談</td><td>Claude 無料プラン</td><td>無料プランあり。有料のProは月20ドル、Maxは月100ドル、Ultraは月200ドル</td></tr>
<tr><td>文章・検索連携</td><td>Gemini（Google）</td><td>無料で利用できるアプリ／サービス。有料版は「Google AI Pro」という名称（旧Gemini Advanced）。日本円価格は公式ページでご確認ください</td></tr>
<tr><td>議事録・文字起こし</td><td>Notta 無料プラン</td><td>月120分まで、1回3分まで、AI要約は月10回まで</td></tr>
<tr><td>画像生成</td><td>Adobe Firefly</td><td>無料の生成枠あり。有料はStandard月9.99ドル〜</td></tr>
<tr><td>画像生成</td><td>Stable Diffusion</td><td>Community Licenseの条件（年間売上100万ドル未満など）を満たせば無料</td></tr>
</table>
<p>Geminiの有料版（Google AI Pro）で何が増えるのか知りたい人は、<a href="/articles/gemini-ai-pro-ryoukin.html">Geminiの有料プラン『Google AI Pro』の料金・無料版との違い</a>の記事をどうぞ。</p>
<p>プレゼン資料づくりにAIを使いたい人は、無料プランから試せる<a href="/articles/ai-slide-hikaku.html">AIスライド作成ツールの比較記事（イルシル・Gamma）</a>もあわせてどうぞ。</p>
<p>ブログ記事のような長めの文章をAIで作りたい人は、無料プラン（月1記事）から試せる<a href="/articles/value-ai-writer.html">SEO記事生成AI「Value AI Writer」の使い方・料金</a>の記事も参考にしてください。</p>
<h2>無料プランの限界はどこ？</h2>
<p>無料プラン共通の限界は「利用回数・時間の上限」と「最新・高性能モデルや便利機能は有料プラン優先」という点です。たとえばNottaの無料プランは1回3分までなので長い会議には向きませんし、ChatGPTの画像作成も無料では制限付きです。毎日仕事で使うようになったら、有料プラン（ChatGPT Plus月20ドル、Claude Pro月20ドルなど）を検討するタイミングです。</p>
<h2>無料で始めるおすすめの順番</h2>
<p>1. ChatGPT無料プランで文章作成と相談を試す<br>2. 目的が決まったら、議事録ならNotta無料枠、画像ならFirefly無料枠を試す<br>3. 「もっと使いたい」と感じたものだけ有料化を検討する</p>
<h2>よくある質問</h2>
<p><strong>Q. 無料のAIツールだけで仕事はできますか？</strong><br>A. 軽い文章作成や相談なら可能です。ただし利用枠や機能に制限があるため、毎日・長時間の業務利用では有料プランの方が現実的です。</p>
<p><strong>Q. 無料プランでもクレジットカード登録は必要ですか？</strong><br>A. サービスによります。登録要否は各公式サイトの申し込み画面でご確認ください。この記事では確認できていない手順は断定していません。</p>
<p><strong>Q. Copilot Proは無料で使えますか？</strong><br>A. Copilot Proは新規販売が終了しています（公式サポートで案内）。個人向けの後継はMicrosoft 365 Premium（月19.99ドル）と案内されています。無料のCopilot自体は制限付きで存続しています。くわしくは<a href="/articles/copilot-microsoft365-premium.html">Copilot Pro終了と後継Microsoft 365 Premiumの解説</a>をご覧ください。</p>
""" + RELATED,
},
{
"id": "chatgpt-claude-gemini-hikaku",
"cat": "定番AI比較",
"title": "ChatGPT・Claude・Gemini比較【2026年版】｜料金は月20ドル前後、違いとおすすめはどれ？",
"desc": "ChatGPT、Claude、Geminiの料金と違いを公式情報で比較。ChatGPT PlusとClaude Proはどちらも月20ドル、Geminiの有料版はGoogle AI Pro。無料プランの有無、向いている用途、初心者の選び方を表で分かりやすく解説します。",
"body": """
<p>AIチャットの定番3つ、ChatGPT・Claude・Gemini。「結局どれを選べばいいの？」に、<strong>料金は公式確認済みの数字、違いは用途ベース</strong>で答えます。</p>
<h2>結論：料金比較表</h2>
<table>
<tr><th></th><th>ChatGPT</th><th>Claude</th><th>Gemini（Google）</th></tr>
<tr><td>無料プラン</td><td>あり（0ドル）</td><td>あり（0ドル）</td><td>あり</td></tr>
<tr><td>個人向け有料</td><td>Go 月8ドル／Plus 月20ドル／Pro 月100ドル〜</td><td>Pro 月20ドル（年払いは月17ドル相当）／Max 月100ドル／Ultra 月200ドル</td><td>有料版は「Google AI Pro」（旧Gemini Advanced）。日本円価格は公式ページでご確認ください</td></tr>
<tr><td>入口の手軽さ</td><td>利用者が多く情報も多い定番</td><td>長文の読み書きを試したい人にも人気の選択肢</td><td>Googleアカウントで始めやすい入口</td></tr>
</table>
<p class="note">※Geminiの有料プランの日本円価格は、公式ページの表示を本記事では確認できていないため記載していません。申し込み前に公式ページでご確認ください。</p>
<h2>どれがおすすめ？用途別の目安</h2>
<p><strong>迷ったらChatGPT</strong>：情報量が多く、画像作成やカスタムGPTなど機能の幅が広いのが強みです。まず無料で始めて、必要ならPlus（月20ドル）へ。<br><strong>文章をたくさん読ませたい・書かせたいならClaudeも候補</strong>：Proは月20ドルでChatGPT Plusと同価格帯です。<br><strong>Googleのサービスをよく使うならGemini</strong>：Googleアカウントとの相性の良さが入口になります。有料版の名称はGoogle AI Proです。</p>
<p>Geminiの有料プランの料金や無料版との違いをくわしく知りたい人は、<a href="/articles/gemini-ai-pro-ryoukin.html">Geminiの有料プラン『Google AI Pro』とは？</a>の記事で解説しています。</p>
<h2>3つとも無料で試せるのが最大のポイント</h2>
<p>3サービスとも無料プランがあるため、「比較記事だけで決めずに、同じ質問を3つに投げて比べてみる」のが一番確実です。1週間ほど無料で併用し、自分の用途で一番しっくりきたものを有料化するのがおすすめです。</p>
<p>調べものに使うなら、回答に出典が付くPerplexityも含めて比べた<a href="/articles/ai-search-hikaku.html">AI検索おすすめ比較</a>も参考にしてください。</p>
<h2>よくある質問</h2>
<p><strong>Q. ChatGPTとClaude、料金はどちらが安いですか？</strong><br>A. 個人向け主力プランはどちらも月20ドル（ChatGPT Plus／Claude Pro）です。Claude Proは年払いだと月17ドル相当になります。</p>
<p><strong>Q. Geminiの有料版の名前と料金は？</strong><br>A. 現在の公式名称は「Google AI Pro」（旧称Gemini Advanced）です。日本円価格は公式ページでご確認ください。本記事では未確認の金額は記載していません。</p>
<p><strong>Q. 初心者はまずどれを使えばいいですか？</strong><br>A. どれも無料で始められます。情報の多さではChatGPTが無難な入口で、気になったらClaudeとGeminiも無料で試して比べるのがおすすめです。</p>

<div class="card">
<p><span class="pr">PR</span></p>
<p><strong>DoraVerse（ドラバース）</strong>｜複数のAIを1つの契約で使えるオールインワンAI</p>
<p>ChatGPT・Claude・Geminiなどを個別に契約する代わりに、複数モデルの利用を1つにまとめられるサービスです。「3大AIを全部試したいけど、契約が増えるのは面倒」という人はチェックしてみてください。</p>
<p><a class="btn" href="https://af.moshimo.com/af/c/click?a_id=5967478&p_id=7342&pc_id=21096&pl_id=93114" rel="nofollow sponsored noopener" target="_blank">DoraVerseの公式サイトを見る</a></p>
<img src="https://i.moshimo.com/af/i/impression?a_id=5967478&p_id=7342&pc_id=21096&pl_id=93114" width="1" height="1" style="border:none" loading="lazy" alt="">
</div>
""" + RELATED,
},

{
"id": "muse-shokai",
"cat": "話題のAIエージェント",
"title": "Museとは？ChatGPTとの違い・始め方と招待コード【2026年版】Metaの個人AIエージェント入門",
"desc": "Muse（ミューズ）とは何かを初心者向けに解説。Metaが作る個人AIエージェントで、ChatGPTとの違い、始め方、無料プランの有無に加え、招待コード TZ4SIU の入力方法（加入後48時間以内・アプリ設定から）を公式情報でまとめます。",
"body": """
<p>「Muse（ミューズ）」は、Metaが提供する<strong>個人専用のAIエージェント</strong>です。チャットで質問に答えるだけのAIと違い、あなた専用のコンピュータの上で動き、あなたのことを覚えながら、調べもの・資料作り・定期的なチェックといった仕事を任せられるのが特徴です。この記事では、Museとは何か、ChatGPTとの違い、始め方、そして招待コードの使い方をまとめます。</p>
<h2>結論：Museとは？</h2>
<table>
<tr><th>項目</th><th>内容（公式情報）</th></tr>
<tr><td>提供元</td><td>Meta</td></tr>
<tr><td>開始</td><td>2026年9月8日にサービス開始</td></tr>
<tr><td>使える地域</td><td>アメリカ、カナダ、日本、シンガポール</td></tr>
<tr><td>使い方</td><td>Web（muse.ai）、iPhone／Androidアプリ、Macアプリ</td></tr>
<tr><td>料金</td><td>無料プラン（利用上限あり）と有料の月額プランあり。具体的な金額は公式のプラン画面（muse.ai/subscriptions／アプリ内）でご確認ください</td></tr>
</table>
<h2>ChatGPTとの違いは？</h2>
<p>ChatGPTが「質問に答えるAIチャット」なのに対し、Museは「仕事を任せられる個人AIエージェント」という位置づけです。Museは利用者ごとに専用のコンピュータを持ち、会話の文脈やあなたの好みを覚え、スケジュールされた定期作業やブラウザを使った作業など、複数ステップの仕事を裏側で進められます。チャット画面だけでなく、作った資料やアプリ、目標管理、フィードといった画面で成果物を受け取れるのも特徴です。</p>
<h2>Museの始め方</h2>
<p>1. muse.ai にアクセスするか、App Store／Google PlayでMuseアプリを入れる（Macアプリもあります）<br>2. アカウントを作成してログインする<br>3. チャットで「やってほしいこと」をそのまま伝えるだけ。無料プランから始められます</p>
<div class="card">
<p><span class="pr">招待コード</span></p>
<p class="price" style="font-size:1.6rem;letter-spacing:.15em">TZ4SIU</p>
<p><strong>コードを入れると何が得するの？</strong></p>
<p>・<strong>入力した人にも招待特典が付きます</strong>。特典は「追加で使える利用枠（トークン）」のような形で付与され、<strong>コードを入力しないと受け取れません</strong>。入力は無料で、数十秒で終わります<br>
・特典の具体的な内容は、入力画面に表示されるその時点のオファー条件で決まります。だからこそ、<strong>始めたらすぐ入力画面を開いて、特典の内容を確認してから確定する</strong>のが確実です<br>
・入力できるのは<strong>加入後48時間以内だけ</strong>。期限を過ぎると入力欄自体が表示されなくなり、特典は受け取れなくなります。「あとでやろう」が一番もったいないパターンです</p>
<p>つまり、Museを始めるなら<strong>「登録 → すぐにコード入力」までがワンセット</strong>。それだけで特典分お得にスタートできます。</p>
<p><strong>コードの入力方法</strong><br>
・iPhone／Androidアプリ：加入後<strong>48時間以内</strong>に、アプリの「設定 ＞ Redeem token（トークンを使う）」から入力<br>
・Web（muse.ai）：「設定 ＞ General ＞ Usage ＞ Redeem invite code」から入力（利用できるアカウントのみ表示されます）</p>
<p class="note">※招待リンクを開いただけではコードを使ったことにはなりません。必ず上記の入力画面でコードを確定してください。入力期限（48時間）を過ぎるとアプリの入力欄は表示されなくなります。</p>
</div>
<h2>よくある質問</h2>
<p><strong>Q. Museは無料で使えますか？</strong><br>A. 無料プランがあります（利用上限あり）。より多く使う人向けに有料の月額プランもあり、金額は公式のプラン画面で確認できます。</p>
<p><strong>Q. Museの招待コードはどこで入力しますか？</strong><br>A. iPhone／Androidアプリでは加入後48時間以内に「設定 ＞ Redeem token」、Webでは「設定 ＞ General ＞ Usage ＞ Redeem invite code」から入力します。コードは TZ4SIU です。</p>
<p><strong>Q. MuseとChatGPTはどちらがおすすめですか？</strong><br>A. 質問への回答や文章作成が中心ならChatGPT、自分のことを覚えて仕事を継続的に任せたいならMuse、という使い分けが目安です。Museは日本でも利用できます。</p>
""" + RELATED,
},
{
"id": "chatgpt-dots-dotmail",
"cat": "話題のAIエージェント",
"title": "ChatGPTの新機能dots（ドッツ）とは？使い方・料金【2026年版】｜Plus月20ドルに含まれ、Dotmailも開始",
"desc": "ChatGPTの常時稼働エージェント「dots」を公式情報で解説。料金はPlus月20ドルに含まれ追加料金なし（公式ヘルプ確認）。始め方はchatgpt.com/dotsから。12月8日開始のDotmail（専用メールアドレス）の対象プランと設定方法もまとめます。",
"body": """
<p>ChatGPTに、チャットを閉じている間も仕事を続ける<strong>常時稼働型のAIエージェント「dots（ドッツ）」</strong>が広がっています。2026年12月2日にPlusプランへの提供が拡大し、12月8日には専用メールアドレス「Dotmail」も発表されました。この記事では、公式ヘルプと公式発表で確認できた内容だけをまとめます。</p>
<h2>結論：dotsの料金はいくら？</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>対象プラン</td><td>ChatGPT Plus／Pro（18歳以上、対応地域。EEA・英国・スイスを含む）、Business（Standard／Premium席）、Enterprise等</td></tr>
<tr><td>料金</td><td><strong>Plusの料金（月20ドル）に含まれ、dots自体の追加料金はありません</strong>（公式ヘルプ）。1日の作業量には上限があり、現在は一時的に上限が引き上げられています</td></tr>
<tr><td>無料プラン</td><td>対象外です。dotsを使うにはPlus以上のプランが必要です</td></tr>
<tr><td>Enterprise</td><td>2027年1月13日までは追加料金なしで利用でき、課金は2027年1月14日から始まります（公式ヘルプ）</td></tr>
</table>
<p class="note">※日本円価格は公式未公表のため、この記事ではドル表記のみにしています。実際の請求額は申し込み画面でご確認ください。</p>
<h2>dotsで何ができる？</h2>
<p>dotsは自分専用のクラウドコンピュータを持ち、連携したアプリを使って、会話の合間も調べもの・資料作成・継続タスクを進められます。公式ヘルプでは、プレゼン資料の作成と更新、インタビュー文字起こしからのコンテンツ作成、アプリの改善（コード作成とテスト）などが例として挙げられています。進め方は「Activity」画面で確認でき、いつでも一時停止できます。</p>
<h2>dotsの始め方</h2>
<p>1. パソコンのブラウザで <strong>chatgpt.com/dots</strong> を開く（デスクトップアプリでも設定可能。iOS／Androidアプリでは「Dot」タブまたはサイドバーの「Dots」から）<br>2. 画面の案内に沿って自分のdotを作成し、名前を付ける<br>3. やってほしい仕事（ゴール）を伝えるだけ。連携アプリは dot のプロフィールの「Customize ＞ Plugins」から確認・接続できます</p>
<p class="note">※モバイルWeb（スマホのブラウザ）には対応していません。またPlusでも提供は段階的に進むため、アカウントによってはまだ表示されない場合があります。</p>
<h2>新発表：Dotmail（12月8日開始）</h2>
<p>12月8日、OpenAIは dots が<strong>専用のメールアドレスを持てる「Dotmail」</strong>を発表しました。自分のdot宛てにタスクをメールで送る、スレッドや添付ファイルを転送する、会話にCCで入れるといった使い方ができ、dotは自分のアドレスから返信します。個人用アドレスには dotmail.com ドメインが使われます。</p>
<table>
<tr><th>プラン</th><th>Dotmailの提供状況（公式発表）</th></tr>
<tr><td>Pro／Business</td><td>12月8日から順次提供開始</td></tr>
<tr><td>Enterprise</td><td>プレビュー提供（管理者向け）</td></tr>
<tr><td>Plus</td><td>近日提供予定（Coming soon）</td></tr>
</table>
<p>設定は、dotに「メールアドレスを作って」と頼むか、Web／デスクトップでdotのプロフィールを開いて行います。自分のGmail等を連携しなくても、dot専用の宛先に送れるのがポイントです。</p>
<h2>よくある質問</h2>
<p><strong>Q. dotsは無料で使えますか？</strong><br>A. 無料プランは対象外です。ChatGPT Plus（月20ドル）以上のプランで利用できます。</p>
<p><strong>Q. dotsに追加料金はかかりますか？</strong><br>A. Plusではプラン料金に含まれ、追加料金はありません（公式ヘルプ）。ただし1日の作業量に上限があり、上限に達するとリセットまで新しいタスクは開始できません。</p>
<p><strong>Q. DotmailはPlusでも使えますか？</strong><br>A. 2026年12月8日の公式発表時点では、ProとBusinessから提供が始まり、Plusは「近日提供予定」と案内されています。</p>
""" + RELATED,
},
{
"id": "nano-banana-3",
"cat": "画像生成AI比較",
"title": "Nano Banana 3とは？使い方と無料で使える場所【2026年版】｜透過背景・レイヤー分割など新機能を解説",
"desc": "Googleが2026年12月8日に発表した画像モデル「Nano Banana 3」を公式ブログで解説。Geminiアプリ・Google検索・Gemini Notebookで使え、18歳以上の全Geminiユーザーが対象（制限は契約により異なる）。透過背景、レイヤー分割、16進コード指定など新機能と始め方をまとめます。",
"body": """
<p>Googleは2026年12月8日、画像生成・編集モデル<strong>「Nano Banana 3」</strong>を発表しました。「画像の一部だけ直したいのに、全体が作り直されてしまう」という不満に応えるモデルで、この記事ではGoogle公式ブログで確認できた内容だけを紹介します。</p>
<h2>結論：Nano Banana 3はどこで・誰が使える？</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>使える場所（全員向け）</td><td>Geminiアプリ、Google検索、Gemini Notebookで順次提供開始（グローバル展開）</td></tr>
<tr><td>対象ユーザー</td><td>18歳以上のすべてのGeminiユーザーが利用可能。ただし利用制限は契約（サブスクリプション）によって異なります</td></tr>
<tr><td>有料契約者向け</td><td>Google AI Pro／Ultra等の契約者は Google Pics、Googleドキュメント／スライド／ドライブ、Google Flowの追加ツールでも利用可能</td></tr>
<tr><td>単体の料金</td><td>公式発表では単体料金は明示されていません。この記事では未確認の金額は書きません。利用条件は各サービスの画面でご確認ください</td></tr>
</table>
<h2>新機能：何が新しくなった？</h2>
<p>1. <strong>部分編集</strong>：タップや指示で対象物を切り分け、そこだけ編集して他はそのまま維持できます<br>2. <strong>レイヤー分割</strong>：1枚の画像を背景・物・文字のレイヤーに分けられます<br>3. <strong>色・フォント指定</strong>：16進コード（hex）で色を指定したり、フォント名で文字の見た目を変えられます<br>4. <strong>透過背景</strong>：ステッカーやアイコンなどを透過背景で作れます<br>5. <strong>一貫性の向上</strong>：複数回の編集でも構図やキャラクター・商品の見た目が崩れにくくなりました。文字の描画や画像内の翻訳も改善されています</p>
<p>出力はネイティブで1K・2Kに対応し、最大4K・8Kへのアップスケール選択肢もあります。生成・編集された画像には、AI生成を見分けられるよう SynthID の電子透かしと C2PA コンテンツ認証情報が付きます。</p>
<h2>Nano Banana 3の使い方（Geminiアプリ）</h2>
<p>1. Geminiアプリ（またはGoogle検索／Gemini Notebook）を開く<br>2. 画像を作りたい内容を文章で伝える。手持ちの画像をアップして「この部分だけ変えて」と指示することもできます<br>3. 「背景を透過にして」「この文字だけ直して」のように、直したい部分を具体的に伝えて少しずつ仕上げます</p>
<p>他の画像生成AIの料金比較は、<a href="/articles/gazou-seisei-ai-hikaku.html">画像生成AIおすすめ比較</a>の記事にまとめています。</p>
<h2>よくある質問</h2>
<p><strong>Q. Nano Banana 3は無料で使えますか？</strong><br>A. 18歳以上のすべてのGeminiユーザーが対象と公式に案内されています。ただし利用できる回数などの制限は契約によって異なるため、無料プランでの上限はアプリ内の表示をご確認ください。</p>
<p><strong>Q. Nano Banana 3の料金はいくらですか？</strong><br>A. 単体料金は公式発表では明示されていません。有料のGoogle AI Pro／Ultra契約者向けには追加の利用場所・ツールが案内されていますが、金額は公式のプラン画面でご確認ください（未確認の金額はこの記事には載せていません）。</p>
<p><strong>Q. 透過背景やレイヤー分割はできますか？</strong><br>A. はい。公式発表では、透過背景での作成、画像のレイヤー分割（背景・物・文字）が新機能として紹介されています。利用できる機能はサービスごとに異なります。</p>
""" + RELATED,
},
{
"id": "claude-ryoukin",
"cat": "定番AI比較",
"title": "Claudeの料金プラン｜無料・Pro月20ドル・Max月100ドル・Ultra月200ドルの違い",
"desc": "Claudeの料金プランを公式情報で解説。無料プラン、Pro月20ドル（年払い月17ドル相当）、Max月100ドル、Ultra月200ドルの違いを利用量・使える機能の表で比較。日本円価格の注意点と初心者向けの選び方も分かります。",
"body": """
<p>「Claudeを使ってみたいけど、無料でどこまで使えて、有料プランはいくらなの？」という人向けに、<strong>Claudeの料金プランを結論から</strong>まとめます。料金はすべてClaude公式の料金ページ（2026年12月10日確認）の情報で、金額は米ドル・税別です。</p>
<h2>結論：Claudeの料金はいくら？</h2>
<table>
<tr><th>プラン</th><th>料金</th><th>利用量の目安</th><th>こんな人向け</th></tr>
<tr><td>Free（無料）</td><td>0ドル</td><td>5時間ごと＋週間の利用制限あり</td><td>まず試したい人。Web検索やファイル作成、Artifactsなども使える</td></tr>
<tr><td>Pro</td><td>月20ドル（年払いなら年200ドル一括＝月17ドル相当）</td><td>Freeより多い（5時間セッションあたりFreeの少なくとも5倍）</td><td>仕事で毎日使う人。Claude CodeやResearch、Opusなどのモデルも使いたい人</td></tr>
<tr><td>Max</td><td>月100ドル</td><td>Proの5倍</td><td>長時間・大量に使うヘビーユーザー</td></tr>
<tr><td>Ultra</td><td>月200ドル</td><td>週間利用量はProの10倍。認証済みアカウントは5時間制限なし</td><td>Maxでも足りない、最大限使いたい人</td></tr>
</table>
<p class="note">※円価格は公式未公表です。実際の請求額は申し込み画面でご確認ください。</p>
<p>ChatGPTやGeminiとの料金・違いの比較は、<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>の記事にまとめています。</p>
<h2>無料プランとProの違い</h2>
<p>無料プランでも、Web検索、ファイル作成とコード実行、メモリ、アプリ・ツール連携、Artifacts、Claude Design／Slides／Docs が使え、Projectsも最大5つまで作れます。ただし利用量は5時間ごと＋週間で制限されます。</p>
<p>Pro（月20ドル）にすると利用量が増え（公式FAQでは5時間セッションあたりFreeの少なくとも5倍）、Claude Code、Projects、Opusなどより多くのモデル、Research、Claude in Chrome、Microsoft 365連携、タスクの引き継ぎ・スケジュール機能が使えるようになります。最上位モデルのFableは、Proでは利用クレジット払いで利用できます。</p>
<p>ほかにも0円で使えるAIツールを知りたい人は、<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>もあわせてどうぞ。</p>
<h2>Max・Ultraはどんな人向け？</h2>
<p><strong>Max（月100ドル）</strong>は、Proの5倍の利用量があるプランです。最上位モデルのFableが週間上限の最大50%までプラン内に含まれ、月100ドル分のAPIクレジットも付きます。新機能の早期アクセスや、混雑時の優先アクセスもあります。</p>
<p><strong>Ultra（月200ドル）</strong>は、週間利用量がProの10倍のプランです。認証済みアカウントは5時間制限がなく、月200ドル分のAPIクレジットが付きます。</p>
<p>なお法人向けには、Enterprise（月20ドル／席＋API利用量に応じた従量課金、年払い）も用意されています。チームでの導入を考えている場合は、公式サイトで最新の条件をご確認ください。</p>
<h2>どのプランを選べばいい？</h2>
<p>迷ったら、まず無料プランで使ってみてください。「すぐに利用制限に達する」「Claude CodeやResearchを使いたい」と感じたらPro（月20ドル）が目安です。MaxやUltraは、Proでも利用量が足りないほど毎日長時間使う人向けなので、初心者がいきなり選ぶ必要はありません。</p>
<h2>よくある質問</h2>
<p><strong>Q. Claudeは無料で使えますか？</strong><br>A. はい。無料プラン（0ドル）があり、Web検索、ファイル作成、Artifactsなども使えます。ただし利用量は5時間ごと＋週間で制限されます。</p>
<p><strong>Q. Claude Proの料金はいくらですか？</strong><br>A. 月20ドル（税別）です。年払いなら年200ドルの一括払いで、月17ドル相当になります。円価格は公式未公表のため、申し込み画面でご確認ください。</p>
<p><strong>Q. MaxとUltraの違いは何ですか？</strong><br>A. Max（月100ドル）はProの5倍の利用量で、月100ドル分のAPIクレジット付きです。Ultra（月200ドル）は週間利用量がProの10倍で、認証済みアカウントは5時間制限なし、月200ドル分のAPIクレジットが付きます。</p>
""" + RELATED,
},
{
"id": "plaud-note",
"cat": "議事録AI比較",
"title": "PLAUD NOTEとは？使い方・料金を解説｜本体27,500円・無料プラン月300分",
"desc": "AIボイスレコーダー「PLAUD NOTE」の使い方と料金を公式情報で解説。本体27,500円（税込）、無料のスタータープランは月300分、Proは年16,800円で月1,200分。録音から文字起こし・要約までの流れと、アプリ型の議事録AIとの違いが分かります。",
"body": """
<p>「会議の録音から議事録づくりまで、もっと手軽にできないかな？」という人に注目されているのが、AIボイスレコーダーの<strong>PLAUD NOTE（プラウドノート）</strong>です。この記事では、PLAUD公式サイトの情報（2026年12月10日確認）をもとに、料金と使い方をまとめます。</p>
<h2>結論：PLAUD NOTEの料金はいくら？</h2>
<p>PLAUD NOTEを使うには、<strong>本体の購入（27,500円・税込）</strong>が必要です。本体購入後は、文字起こしの利用量に応じてメンバーシッププランを選びます。</p>
<table>
<tr><th>項目</th><th>料金</th><th>内容</th></tr>
<tr><td>本体</td><td>27,500円（税込）</td><td>カード型のAIボイスレコーダー本体</td></tr>
<tr><td>スターター</td><td>無料</td><td>月300分まで文字起こし</td></tr>
<tr><td>Pro</td><td>年16,800円（月1,400円相当）</td><td>月1,200分まで文字起こし</td></tr>
<tr><td>Unlimited</td><td>年40,000円（月約3,333円相当）／月払いは月5,000円</td><td>文字起こし無制限（1日24時間まで）</td></tr>
<tr><td>Team</td><td>年50,600円／ユーザー</td><td>組織向けプラン</td></tr>
</table>
<p class="note">※ProとUnlimitedには最大7日間の無料体験があります。</p>
<h2>PLAUD NOTEでできること</h2>
<p>PLAUD NOTEは、専用MagSafeケースでスマホの背面に装着できる<strong>薄型カードサイズのAIボイスレコーダー</strong>です。本体で録音し、アプリでAI文字起こし・要約まで行えます。</p>
<p>・連続録音30時間、待機60日、ストレージ64GB<br>・文字起こしは112言語以上に対応</p>
<h2>使い方（3ステップ）</h2>
<p>1. <strong>本体のボタンで録音開始</strong>：対面の会議では本体を机に置いて録音します。通話録音モードもあります<br>2. <strong>録音データがアプリへ転送される</strong><br>3. <strong>アプリで文字起こし・要約を確認する</strong></p>
<h2>アプリ型の議事録AIとの違い</h2>
<p>PLAUD NOTEは専用デバイスで録音する<strong>ハード型</strong>です。スマホがなくても録音でき、録音開始もボタン1つで簡単なのが強みです。一方、Nottaなどは<strong>アプリ型</strong>で、本体を買わずにスマホやPCだけで使えます。アプリ型の料金や無料枠は、<a href="/articles/gijiroku-ai-osusume.html">議事録AIおすすめ比較</a>の記事で比べています。</p>
<h2>こんな人におすすめ</h2>
<p>・対面の会議や打ち合わせが多く、ボタン1つですぐ録音を始めたい人<br>・スマホのアプリを立ち上げずに録音したい人<br>・録音から文字起こし・要約までをまとめて済ませたい人</p>
<h2>よくある質問</h2>
<p><strong>Q. PLAUD NOTEは無料で使えますか？</strong><br>A. 本体（27,500円・税込）の購入が必要です。本体購入後は、無料のスタータープランで月300分まで文字起こしできます。</p>
<p><strong>Q. PLAUD NOTEの本体価格はいくらですか？</strong><br>A. 27,500円（税込）です。</p>
<p><strong>Q. Nottaとの違いは何ですか？</strong><br>A. PLAUD NOTEは専用デバイスで録音するハード型、Nottaはスマホ・PCのアプリで使うアプリ型です。PLAUD NOTEはスマホなしでもボタン1つで録音でき、Nottaは本体の購入が不要です。</p>
""" + RELATED,
},
{
"id": "gemini-ai-pro-ryoukin",
"cat": "定番AI比較",
"title": "Geminiの有料プラン『Google AI Pro』とは？料金月19.99ドル・無料版との違い",
"desc": "Geminiの有料プラン『Google AI Pro』の料金と無料版との違いをGoogle公式情報で解説。月19.99ドル（年払い199.99ドル）でGemini 4 Neon、利用量は無料版の4倍、ストレージ5TB、YouTube Premium Lite付き。AI Plus・AI Ultraとの違いも表で比較します。",
"body": """
<p>「Geminiを無料で使っているけど、有料プランにすると何が変わるの？いくらかかるの？」という人向けに、Geminiの有料プラン<strong>「Google AI Pro」の料金と無料版との違い</strong>を結論からまとめます。情報はすべてGoogle公式のプランページ（2026年12月11日確認）に基づき、金額は米ドル表記です。</p>
<h2>結論：Google AI Proの料金はいくら？</h2>
<p>Google AI Proの料金は<strong>月19.99ドル（年払いなら199.99ドル）</strong>です。Googleの有料AIプランは「AI Plus」「AI Pro」「AI Ultra」の3種類があり、Geminiの有料版として中心になるのがAI Proです。なお、旧「Gemini Advanced」で探している人は、現在のAI Proが該当します。</p>
<p class="note">※円価格は公式未公表です（公式プランページで確認できていません）。実際の請求額は申し込み画面でご確認ください。</p>
<h2>プラン比較表：無料・AI Plus・AI Pro・AI Ultra</h2>
<table>
<tr><th></th><th>無料版</th><th>AI Plus</th><th>AI Pro</th><th>AI Ultra</th></tr>
<tr><td>料金</td><td>0ドル</td><td>料金は公式サイトで確認</td><td>月19.99ドル（年払い199.99ドル）</td><td>月99.99ドルから（5xプラン）</td></tr>
<tr><td>ストレージ</td><td>15GB（Googleアカウント標準）</td><td>400GB</td><td>5TB</td><td>20TBから（20xプランは30TB）</td></tr>
<tr><td>Geminiの利用量の目安</td><td>標準</td><td>非AIプランの2倍</td><td>非AIプランの4倍</td><td>Proの5倍（20xプランもあり）</td></tr>
<tr><td>使えるモデル</td><td>Geminiアプリ（無料版）</td><td>Gemini 4 Hydrogen</td><td>Gemini 4 Neon</td><td>Gemini 4 Carbon（最上位）</td></tr>
</table>
<p>ChatGPTやClaudeとの料金・使い分けは、<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>の記事で比べています。</p>
<h2>無料版とAI Proの違い</h2>
<p>無料版でもGeminiアプリは使え、ストレージはGoogleアカウント標準の15GBです。AI Pro（月19.99ドル）にすると、主に次の点が変わります。</p>
<p>・<strong>利用量</strong>：Geminiの利用量が非AIプランの4倍になります<br>
・<strong>モデル</strong>：上位モデルの<strong>Gemini 4 Neon</strong>が使えます（コンテキストウィンドウ100万トークン）<br>
・<strong>Googleアプリ連携</strong>：Gmail・ドキュメント・スプレッドシート・ドライブ・スライドの中でGeminiが使えます<br>
・<strong>ストレージ</strong>：5TBに増えます<br>
・<strong>特典</strong>：YouTube Premium Lite（個人プラン）、Google Home Premium Standard、Google Cloudクレジット月10ドル、Google Flowクレジット月1,000が付きます<br>
・<strong>家族共有</strong>：家族最大5人と共有できます</p>
<p>ほかの無料AIツールと組み合わせて0円で始めたい人は、<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>も参考にしてください。</p>
<h2>AI Plus・AI Ultraとの違い</h2>
<p><strong>AI Plus</strong>は、ストレージ400GB、Geminiの利用量が非AIプランの2倍、Gemini 4 Hydrogen、Gemini in Gmail、Google Flowクレジット月200が付く入門的なプランです。料金は公式サイトでご確認ください。</p>
<p><strong>AI Ultra</strong>は月99.99ドルから（5xプラン）の最上位プランで、Proの5倍の利用量（20xプランもあり）、最上位モデルのGemini 4 Carbon、ストレージ20TBから（20xプランは30TB）、YouTube Premium Family、Project Genieなど新機能の早期アクセス、Google Cloudクレジット月40ドル（5x）が付きます。</p>
<h2>AI Proはこんな人におすすめ</h2>
<p>・無料版で利用量の上限に届くことが増えてきた人<br>
・GmailやGoogleドキュメントなど、普段使っているGoogleアプリの中でGeminiを使いたい人<br>
・Googleフォトやドライブの容量が足りず、ストレージも増やしたい人（5TB）<br>
・YouTube Premium Liteや家族共有もまとめて活用したい人</p>
<p>なお、2026年12月に発表された新しいGeminiエージェントは無料で提供されます（先行は米国・カナダ・オーストラリア・韓国）。くわしくは<a href="/articles/gemini-agent.html">Geminiの新エージェントとは？</a>で解説しています。</p>
<p>同じ価格帯の有料AIとして、Claude Pro（月20ドル）とも比べたい人は<a href="/articles/claude-ryoukin.html">Claudeの料金プラン</a>の記事もあわせてどうぞ。</p>
<h2>申し込み前の注意点</h2>
<p>・<strong>円価格は公式未公表</strong>：この記事はドル表記のみです。実際の請求額は申し込み画面でご確認ください<br>
・<strong>対象は個人のGoogleアカウントのみ</strong>：仕事用・学校用など組織管理のアカウントでは申し込めません<br>
・<strong>学生向けの案内</strong>：学生は1年間無料の案内があります。対象条件は公式ページでご確認ください</p>
<h2>よくある質問</h2>
<p><strong>Q. Geminiの有料プランはいくらですか？</strong><br>A. 中心となるGoogle AI Proは月19.99ドル（年払い199.99ドル）です。上位のAI Ultraは月99.99ドルから、入門的なAI Plusの料金は公式サイトでご確認ください。円価格は公式未公表のため、申し込み画面で確認してください。</p>
<p><strong>Q. Google AI Proと無料版の違いは何ですか？</strong><br>A. AI ProではGeminiの利用量が非AIプランの4倍になり、Gemini 4 Neon、Gmailやドキュメントなどでの Gemini、ストレージ5TB、YouTube Premium Lite（個人プラン）などが使えます。無料版のストレージはGoogleアカウント標準の15GBです。</p>
<p><strong>Q. Gemini Advancedは今どうなっていますか？</strong><br>A. 旧「Gemini Advanced」で探している人は、現在のGoogle AI Proが該当します。料金は月19.99ドル（年払い199.99ドル）です。</p>
""" + RELATED,
},
{
"id": "ai-slide-hikaku",
"cat": "AIスライド作成",
"title": "AIスライド作成おすすめ比較｜イルシル月1,848円とGamma無料プランの違い",
"desc": "AIスライド作成ツールを公式情報で比較。イルシルは無料プラン資料3個まで・パーソナル月1,848円（税込）でPDF・PowerPoint書き出し対応。Gammaは無料プランで1回10枚まで生成・書き出し対応。日本語資料か海外製の手軽さか、選び方が分かります。",
"body": """
<p>「会議やプレゼンの資料づくりに時間がかかる」という人向けに、テーマや文章を入れるだけでスライドのたたき台を作ってくれる<strong>AIスライド作成ツール</strong>を比較します。取り上げるのは国産の「イルシル」と海外製の「Gamma」の2つです。料金はすべて公式サイト（2026年12月12日確認）の情報です。</p>
<h2>結論：AIスライド作成はどれがおすすめ？</h2>
<table>
<tr><th>ツール</th><th>無料プラン</th><th>有料プランの入口価格</th><th>書き出し</th><th>向いている人</th></tr>
<tr><td>イルシル</td><td>あり。作成できる資料3個まで、AIデザイン生成 月3枚</td><td>パーソナル 月1,848円／人（税込・月契約）</td><td>パーソナル以上でPDF・PowerPoint（無料プランは非対応）</td><td>日本語のビジネス資料をしっかり作りたい人</td></tr>
<tr><td>Gamma</td><td>あり。1回の指示で最大10枚まで生成、クレジットカード登録不要</td><td>Plus 月8ドル</td><td>無料プランでもPDF・PPTX・PNG・Googleスライドへ書き出し可</td><td>まず無料で手軽に試したい人</td></tr>
</table>
<p class="note">※Gammaの日本円価格は公式未公表のため、ドル表記のみとしています。実際の請求額は申し込み画面でご確認ください。</p>
<h2>イルシルの料金と無料プラン</h2>
<p>イルシルは、入力した文章やテーマから、構成・文章・デザインまで含めたスライド資料を作る国産のAI資料作成ツールです。</p>
<table>
<tr><th>プラン</th><th>料金（税込）</th><th>主な内容</th></tr>
<tr><td>フリー</td><td>0円</td><td>作成できる資料3個まで、AIデザイン生成 月3枚、かんたんレポート生成 月3枚。外部データ出力（書き出し）は非対応</td></tr>
<tr><td>パーソナル</td><td>月契約 1,848円／人、半年契約 9,900円、年間契約 17,160円</td><td>資料数無制限、AIデザイン生成 月40枚、かんたんレポート生成 月10枚、PDF・PowerPointへ書き出し可</td></tr>
<tr><td>パーソナルプラス</td><td>年間契約 66,000円のみ（月あたり5,500円は年額を12で割った目安）</td><td>AIデザイン生成 月200枚／人、メンバー招待・ライブラリ機能</td></tr>
</table>
<p><strong>無料トライアル</strong>：パーソナル／パーソナルプラスの「年間プラン」を新規で申し込む場合に限り、3日間の無料トライアルがあります。終了後は自動で有料プランに移行するため、続けない場合は期間内に解約してください（期間内の解約なら無料です）。</p>
<h2>Gammaの料金と無料プラン</h2>
<p>Gammaは、テーマや文章からプレゼン資料のほか、文書・Webサイト・SNS投稿・画像も作れる海外製のツールです。</p>
<table>
<tr><th>プラン</th><th>料金</th><th>主な内容</th></tr>
<tr><td>Free</td><td>0ドル</td><td>1回の指示で最大10枚まで生成。PDF・PPTXからの取り込み、PDF・PPTX・PNG・Googleスライドへの書き出しに対応。クレジットカード登録不要</td></tr>
<tr><td>Plus</td><td>月8ドル</td><td>Gammaのロゴ（ブランディング）削除、高度なAI画像モデル、1回の指示で最大100枚まで生成</td></tr>
<tr><td>Pro</td><td>月20ドル</td><td>Plusの内容に加え、プレミアムAI画像モデル、カスタムブランディング、詳細な分析・高度な共有、独自ドメイン最大10件まで公開可</td></tr>
<tr><td>Ultra</td><td>公式サイトで確認</td><td>Proの20倍のAI利用量、最先端モデル、独自ドメイン最大100件、新機能の早期アクセス</td></tr>
</table>
<p class="note">※Gammaの円価格は公式未公表です。料金はUSD表記で、Ultraの金額は公式料金ページでご確認ください。</p>
<h2>日本語の資料ならイルシル、手軽さならGamma（選び方）</h2>
<p><strong>日本語のビジネス資料を作る機会が多い</strong>なら、国産のイルシルが候補です。PDFやPowerPointへの書き出しはパーソナル（月1,848円）以上で使えるので、無料プランで操作感を確かめてから有料化を検討する流れが自然です。</p>
<p><strong>まずお金をかけずに試したい</strong>なら、Gammaの無料プランが手軽です。クレジットカード登録なしで始められ、無料のままPDFやPPTXへ書き出せます。たくさんの枚数を一度に作りたくなったら、最大100枚まで生成できるPlus（月8ドル）が次の選択肢です。</p>
<p>スライドの中身（構成や文章）をChatGPTなどのAIチャットで先に練っておくと、仕上がりが安定します。どのAIチャットを使うか迷ったら<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>を、0円で使えるAIをまとめて知りたい人は<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>も参考にしてください。</p>
<h2>よくある質問</h2>
<p><strong>Q. AIスライド作成は無料で使えますか？</strong><br>A. はい。イルシルはフリープランで資料3個まで、Gammaは無料プランで1回の指示につき最大10枚まで作れます。Gammaはクレジットカード登録不要で始められます。</p>
<p><strong>Q. イルシルの料金はいくらですか？</strong><br>A. パーソナルが月契約1,848円／人、半年契約9,900円、年間契約17,160円です。パーソナルプラスは年間契約66,000円のみです（いずれも税込・公式確認）。</p>
<p><strong>Q. 作ったスライドはPowerPointで編集できますか？</strong><br>A. 両ツールともPowerPoint形式で書き出せます。イルシルはパーソナル以上のプランでPDF・PowerPointへの書き出しに対応し、Gammaは無料プランでもPPTXへ書き出せます。</p>
""" + RELATED,
},
{
"id": "aiarty-image-enhancer",
"cat": "画像生成AI比較",
"title": "Aiarty Image Enhancerとは？使い方・料金を解説｜買い切り79ドル〜・無料体験あり",
"desc": "画像高画質化AI「Aiarty Image Enhancer」の使い方と料金を公式情報で解説。最大32Kへのアップスケール、ノイズ・ぼやけ補正に対応。料金は1年59ドル（定価85ドル）／買い切りライフタイム79ドル（定価155ドル）で、無料体験と7日間のPremium Passもあります。",
"body": """
<p>「古い写真や小さい画像を、きれいに大きくしたい」という人向けに、画像高画質化AI<strong>「Aiarty Image Enhancer（アイアーティ）」の料金と使い方</strong>を結論からまとめます。情報はAiarty公式サイト（2026年12月12日確認）に基づき、金額はすべて米ドル表記です。</p>
<h2>結論：Aiartyの料金はいくら？</h2>
<table>
<tr><th>プラン</th><th>価格（公式サイト表示）</th><th>使える台数</th><th>更新</th></tr>
<tr><td>1年ライセンス</td><td>59ドル（定価85ドル）</td><td>1台</td><td>1年間</td></tr>
<tr><td>ライフタイム（買い切り）</td><td>79ドル（定価155ドル）</td><td>3台まで</td><td>買い切り・無料アップデート付き</td></tr>
</table>
<p class="note">※公式サイトではセール価格で表示されることがあり、価格は変動します。購入前に公式サイトで最新の価格をご確認ください。30日間の返金保証があります。</p>
<p>サブスクリプションではなく<strong>買い切りプランがある</strong>点が、月額制の画像生成AIとの大きな違いです。</p>
<h2>Aiartyでできること</h2>
<p>Aiarty Image Enhancerは、PCにインストールして使うデスクトップソフト（Windows／Mac対応）です。低解像度・ノイズ・ぼやけのある画像をAIで補正し、4K〜最大32Kへアップスケールできます。</p>
<p>・<strong>アップスケール</strong>：小さい画像を高解像度に拡大<br>
・<strong>ノイズ除去</strong>：ざらつきのある画像をなめらかに<br>
・<strong>ぼやけ補正</strong>：ピントの甘い画像をくっきりさせる<br>
・<strong>顔の復元</strong>：人物の顔をきれいに補正<br>
・<strong>オフライン対応</strong>：処理は自分のPC上で行います</p>
<h2>使い方（4ステップ）</h2>
<p>一般的な流れは次のとおりです。<br>
1. 公式サイトからソフトをダウンロードし、PCにインストールする<br>
2. 高画質化したい画像を読み込む<br>
3. AIモデルを選んで補正・アップスケールする<br>
4. 仕上がりを確認して書き出す</p>
<h2>無料で試す方法（トライアルとPremium Pass）</h2>
<p><strong>無料トライアル</strong>：機能制限付きで無料で試せます（書き出しは比較画像形式などに制限があります）。</p>
<p><strong>Premium Pass</strong>：ライセンスコードで有効化すると、7日間すべての機能を無料で使えます。透かしなしで、バッチ処理（まとめて処理）も可能です。購入前にしっかり試したい人はこちらが便利です。</p>
<h2>こんな人におすすめ</h2>
<p>・古い写真や小さい画像を高画質にしたい人<br>
・画像生成AIで作った画像を、もっと大きく・くっきり仕上げたい人<br>
・月額のサブスクより、買い切りでずっと使いたい人<br>
・画像を外部にアップロードせず、自分のPC上で処理したい人</p>
<p>画像そのものを新しく作りたい場合は、<a href="/articles/gazou-seisei-ai-hikaku.html">画像生成AIおすすめ比較</a>や、Geminiで使える<a href="/articles/nano-banana-3.html">Nano Banana 3の使い方</a>の記事を参考にしてください。生成した画像の仕上げにAiartyを組み合わせる使い方もできます。</p>
<h2>よくある質問</h2>
<p><strong>Q. Aiarty Image Enhancerは無料で使えますか？</strong><br>A. 機能制限付きの無料トライアルがあります。また、7日間すべての機能を無料で使える「Premium Pass」（透かしなし・バッチ処理可）も用意されています。</p>
<p><strong>Q. 買い切りプランの料金はいくらですか？</strong><br>A. ライフタイム（買い切り）は公式サイトで79ドル（定価155ドル）と表示されています。3台まで使え、無料アップデート付きです。セール価格は変動するため、購入前に公式サイトでご確認ください。</p>
<p><strong>Q. 画像生成AIとの違いは何ですか？</strong><br>A. 画像生成AIは文章などから新しい画像を作るのに対し、Aiartyは既存の画像を補正・高画質化するソフトです。生成ではなく、手持ちの画像をきれいにする用途に向いています。</p>
""" + RELATED,
},
{
"id": "value-ai-writer",
"cat": "AIライティング",
"title": "Value AI Writerとは？SEO記事生成AIの使い方・料金｜無料プランあり・有料は月840円〜",
"desc": "SEO記事生成AI「Value AI Writer」の使い方と料金を公式情報で解説。無料プランは月1記事、有料は月840円（税込）〜、人気のベーシックは月2,800円で月10記事。GPT-4o・Claude・Geminiから本文のAIを選べ、WordPress連携にも対応。使い方3ステップと注意点も分かります。",
"body": """
<p>「ブログ記事を書く時間が足りない」「SEOを意識した記事のたたき台をAIで作りたい」という人向けに、GMOデジロック株式会社が提供するSEO特化の記事生成AI<strong>「Value AI Writer（バリューAIライター）」の料金と使い方</strong>を結論からまとめます。情報はすべて公式サイト（2026年12月13日確認）に基づき、料金は税込・月額です。</p>
<h2>結論：Value AI Writerの料金はいくら？</h2>
<table>
<tr><th>プラン</th><th>月額（税込）</th><th>月の記事数</th><th>初回増量時</th></tr>
<tr><td>フリー</td><td>0円</td><td>1記事</td><td>3記事</td></tr>
<tr><td>エントリー</td><td>840円</td><td>3記事</td><td>6記事</td></tr>
<tr><td>エントリープラス</td><td>1,400円</td><td>5記事</td><td>10記事</td></tr>
<tr><td>ベーシック（公式表記「人気No.1」）</td><td>2,800円</td><td>10記事</td><td>20記事</td></tr>
<tr><td>ベーシックプラス</td><td>5,480円</td><td>20記事</td><td>40記事</td></tr>
<tr><td>プロ</td><td>10,780円</td><td>50記事</td><td>100記事</td></tr>
<tr><td>エキスパート</td><td>43,780円</td><td>400記事</td><td>800記事</td></tr>
</table>
<p>1記事あたりの目安は、ベーシックで約280円〜（初回増量時は約140円〜）と公式サイトで案内されています。まずは無料のフリープラン（月1記事、初回は3記事）で仕上がりを確かめてから、必要な記事数に合わせて有料プランを選ぶ流れが無理がありません。</p>
<p class="note">※「1記事」のカウントは、タイトル・見出しを生成した時点で発生します（公式FAQ）。本文まで作らなくても1記事分を使う点に注意してください。</p>
<h2>Value AI Writerとは？使えるAIモデル</h2>
<p>Value AI Writerは、キーワードを入れるだけで、タイトル・見出し構成・本文までをSEOを意識して作れる記事生成AIです。タイトルと見出しの生成にはGPT-4oが使われ、<strong>本文はGPT-4o／GPT-4.1／Claude 4.0／Gemini 2.5 Proの中から選べます</strong>（全プラン共通）。</p>
<table>
<tr><th>生成する部分</th><th>使われるAI（公式）</th></tr>
<tr><td>タイトル・見出し</td><td>GPT-4o</td></tr>
<tr><td>本文</td><td>GPT-4o／GPT-4.1／Claude 4.0／Gemini 2.5 Proから選択</td></tr>
</table>
<h2>Value AI Writerの使い方（3ステップ）</h2>
<p>1. <strong>キーワードを入力して記事を生成</strong>：キーワードを入れ、表示されたタイトル案から選び、見出し構成を選んで記事を生成します<br>2. <strong>生成された記事を目視でチェック・調整</strong>：内容が正しいか、自分の言葉で補うところはないかを確認します<br>3. <strong>WordPressに下書き・投稿</strong>：WordPress連携を使えば、そのまま下書き保存や投稿ができます</p>
<h2>主な機能</h2>
<p>・<strong>タイトル生成</strong>と<strong>見出し構成生成</strong>：見出しは「キーワードから」と「検索結果を参考に」の2方式。プロプラン以上は検索結果から選ぶこともできます<br>
・<strong>本文生成</strong>：見出しごとに本文を作成<br>
・<strong>HTML変換・WordPress連携・記事インポート</strong><br>
・<strong>事前学習・リライト・画像生成</strong><br>
・<strong>一括記事作成・キーワード発掘</strong><br>
・<strong>スマホ・タブレット対応</strong></p>
<h2>使う前に知っておきたい注意点</h2>
<p>・<strong>公開前の確認は必須</strong>：公式FAQでも、生成された文章は必ずしも正確ではないため、公開前に内容を確認するよう案内されています。料金や数字、固有名詞は特に自分で確かめましょう<br>
・<strong>商用利用</strong>：コンテンツポリシー・利用規約に従えば商用利用できます（公式FAQ）<br>
・<strong>記事数のカウント</strong>：タイトル・見出しを生成した時点で1記事としてカウントされます<br>
・<strong>支払い方法</strong>：クレジットカード、Yahoo!ウォレット、WebMoney、コンビニ決済、銀行振込・郵便振替に対応しています</p>
<h2>こんな人におすすめ</h2>
<p>・ブログやオウンドメディアの記事を、SEOを意識した構成で効率よく作りたい人<br>
・WordPressで運営していて、生成から下書き保存までをまとめて済ませたい人<br>
・本文を書くAI（GPT・Claude・Gemini）を自分で選びたい人</p>
<p>まずは0円でAIの文章作成を試したい人は、ChatGPTやClaudeの無料プランも含めた<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>もあわせてどうぞ。</p>
<div class="card aff">
<div class="aff-head"><span class="pr">PR</span><span class="aff-kind">AI文章作成ツール</span></div>
<p class="aff-name">Value AI Writer（バリューAIライター）</p>
<p>キーワードを入れるだけで、タイトル・見出し・本文までSEOを意識した記事をAIで作れる記事生成ツールです。無料のフリープラン（月1記事）から試せます。最新の料金やプラン内容は公式サイトでご確認ください。</p>
<p><a class="btn" href="https://px.a8.net/svt/ejp?a8mat=4BILSQ+201K2A+1JUK+1HL85U" rel="nofollow sponsored noopener" target="_blank">Value AI Writerの公式サイトを見る</a></p>
<img border="0" width="1" height="1" src="https://www19.a8.net/0.gif?a8mat=4BILSQ+201K2A+1JUK+1HL85U" alt="">
</div>
<h2>よくある質問</h2>
<p><strong>Q. Value AI Writerは無料で使えますか？</strong><br>A. はい。フリープラン（0円）で月1記事まで作成できます（初回は増量で3記事）。有料プランは月840円（税込）のエントリーからです。</p>
<p><strong>Q. 生成した記事は商用利用できますか？</strong><br>A. コンテンツポリシー・利用規約に従えば商用利用できます（公式FAQ）。ただし生成された文章は必ずしも正確ではないため、公開前に必ず内容を確認してください。</p>
<p><strong>Q. 「1記事」はいつカウントされますか？</strong><br>A. タイトル・見出しを生成した時点で1記事としてカウントされます（公式FAQ）。本文まで生成しなくても記事数を使う点に注意してください。</p>
""" + RELATED,
},
{
"id": "chatgpt-go",
"cat": "ChatGPT入門",
"title": "ChatGPT Goとは？月8ドルの安いプランとPlus月20ドルの違い・向いている人",
"desc": "ChatGPT Goを公式ヘルプで解説。料金は月8ドル（米国価格・月払いのみ）で、無料プランより画像生成・ファイルアップロード・データ分析の枠とメモリが拡大。Plus月20ドルとの違い、申し込み手順、向いている人を表で分かりやすくまとめます。",
"body": """
<p>「ChatGPTの無料プランだと枠が足りない。でもPlus（月20ドル）は少し高い」という人向けに、その間にある低価格プラン<strong>「ChatGPT Go」</strong>を結論から解説します。情報はOpenAI公式ヘルプ「What is ChatGPT Go?」（2026年12月13日確認）と公式料金ページに基づいています。</p>
<h2>結論：ChatGPT Goの料金はいくら？</h2>
<table>
<tr><th>項目</th><th>内容（公式確認）</th></tr>
<tr><td>料金</td><td>月8ドル（米国価格）</td></tr>
<tr><td>支払い</td><td>月払いのみ（年払いなし）。いつでも解約できます</td></tr>
<tr><td>提供地域</td><td>ChatGPTが使えるすべての国。購入は原則USD（一部の国では現地通貨で請求）</td></tr>
<tr><td>位置づけ</td><td>無料プランとPlus（月20ドル）の間の低価格プラン</td></tr>
</table>
<p class="note">※日本円での価格は公式未公表です。実際の請求額は申し込み画面でご確認ください。</p>
<h2>無料プラン・Go・Plusの違い（比較表）</h2>
<table>
<tr><th></th><th>無料</th><th>Go</th><th>Plus</th></tr>
<tr><td>料金</td><td>0ドル</td><td>月8ドル</td><td>月20ドル</td></tr>
<tr><td>日常のテキストチャット</td><td>無制限</td><td>無制限</td><td>利用可</td></tr>
<tr><td>画像生成・ファイルアップロード・高度なデータ分析</td><td>制限付き</td><td>無料より枠が拡大</td><td>利用可</td></tr>
<tr><td>プロジェクト・タスク・カスタムGPT</td><td>—</td><td>使える</td><td>使える</td></tr>
<tr><td>推論・モデル</td><td>—</td><td>推論モード（GPT-5.6 Luna）。GPT-5.6 Solやレガシーモデルは対象外</td><td>高度な推論モデル、新機能の早期アクセス</td></tr>
<tr><td>広告</td><td>—</td><td>表示される場合がある（一部地域でテスト中）</td><td>広告なし</td></tr>
</table>
<p class="note">※各プランの細かな利用枠は変更されることがあります。最新情報は公式料金ページをご確認ください。</p>
<h2>無料プランからGoにすると何が変わる？</h2>
<p>日常のテキストチャットは、無料プランでもGoでも無制限で使えます。Goにすると、そのうえで次の点が広がります。</p>
<p>・<strong>画像生成・ファイルアップロード・高度なデータ分析（Pythonなど）</strong>の利用枠が拡大<br>
・<strong>メモリ（コンテキスト）</strong>が拡大し、より長いやり取りや過去の内容を踏まえた会話がしやすくなる<br>
・<strong>プロジェクト、タスク、カスタムGPT、Library</strong>が使える<br>
・<strong>音声モード</strong>も含まれる<br>
・<strong>推論モード</strong>：Webでは「Think」、モバイルでは「＋」メニューの「Think harder」から、推論モード（GPT-5.6 Luna）を使えます</p>
<h2>Goでできないこと・注意点</h2>
<p>・<strong>GPT-5.6 Solは含まれません</strong>。4oなどの旧モデル（レガシーモデル）も使えません<br>
・<strong>API利用は含まれず別料金</strong>です<br>
・<strong>広告が表示される場合があります</strong>（一部地域の対象ユーザーで広告をテスト中。Plusには広告なし）<br>
・<strong>年払いはありません</strong>（月払いのみ）</p>
<h2>GoとPlus、どっちを選ぶ？</h2>
<p><strong>Go（月8ドル）は「無料プランの枠が足りない人向け」</strong>です。画像生成やファイルのアップロードをもう少し使いたい、プロジェクトやカスタムGPTも試したい、という人にちょうどいいプランです。</p>
<p><strong>Plus（月20ドル）は「高度な推論・最新機能を使いたい人向け」</strong>です。仕事で毎日使い、より高度な推論モデルや新機能の早期アクセスまで欲しい人、広告なしで使いたい人はPlusを選びましょう。</p>
<p>ChatGPTの始め方やPro・Businessを含む全プランの料金は、<a href="/articles/chatgpt-hajimekata.html">ChatGPTの始め方と料金プラン</a>の記事にまとめています。お金をかけずにAIを使いたい人は<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>も参考にしてください。</p>
<h2>ChatGPT Goの申し込み方法</h2>
<p>1. ChatGPTにログインする<br>2. プロフィールアイコンを開き、「Upgrade Plan」を選ぶ<br>3. 「Try Go」を選んで手続きを進める</p>
<p>公式情報は<a href="https://chatgpt.com/pricing" target="_blank" rel="noopener">ChatGPT公式料金ページ</a>と<a href="https://help.openai.com/en/articles/11989085-what-is-chatgpt-go" target="_blank" rel="noopener">OpenAI公式ヘルプ「What is ChatGPT Go?」</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. ChatGPT Goの料金はいくらですか？</strong><br>A. 月8ドル（米国価格）です。月払いのみで年払いはなく、いつでも解約できます。日本円での価格は公式未公表のため、申し込み画面でご確認ください。</p>
<p><strong>Q. ChatGPT GoとPlusの違いは何ですか？</strong><br>A. Go（月8ドル）は無料プランの画像生成・アップロード・データ分析などの枠を広げる低価格プランで、GPT-5.6 Solは含まれず、広告が表示される場合があります。Plus（月20ドル）は高度な推論モデルや新機能の早期アクセスを含む上位プランで、広告はありません。</p>
<p><strong>Q. ChatGPT GoでAPIは使えますか？</strong><br>A. 使えません。API利用はGoに含まれず、別料金です。</p>
""" + RELATED,
},
{
"id": "gpt-6-3-astra",
"cat": "ChatGPT入門",
"title": "GPT-6.3 Astraとは？ChatGPTの新モデル｜料金は据え置き・利用枠3倍・動画と音声を直接理解",
"desc": "OpenAIが2026年12月11日に発表したGPT-6.3 Astraを公式発表で解説。ChatGPT Plus／Pro／Businessでは利用量がGPT-6.2 Astraの3倍、API料金は入力8ドル・出力40ドル（100万トークンあたり）で据え置き。動画・音声の直接理解やpersistent modeの使い方も表でまとめます。",
"body": """
<p>OpenAIは2026年12月11日、ChatGPTとCodexの新しいフラッグシップモデル<strong>「GPT-6.3 Astra」</strong>を発表しました。コーディング、視覚デザイン、専門的な業務向けのモデルで、<strong>初めて動画と音声を直接理解できる</strong>のが大きな特徴です。この記事では、OpenAI公式発表（2026年12月14日確認）で確認できた内容だけをまとめます。</p>
<h2>結論：GPT-6.3 Astraは誰が・いくらで使える？</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>発表日</td><td>2026年12月11日</td></tr>
<tr><td>使える場所</td><td>ChatGPTとCodex。APIではモデルID <code>gpt-6.3-astra</code></td></tr>
<tr><td>対象プラン</td><td>Plus／Pro／Business／Edu／Enterpriseのユーザーへ順次展開</td></tr>
<tr><td>無料プラン</td><td>無料プランでの提供は公式発表では案内されていません</td></tr>
<tr><td>ChatGPTでの利用量</td><td>Plus／Pro／Businessでは、GPT-6.2 Astraと比べて利用量が3倍に拡大</td></tr>
<tr><td>API料金</td><td>GPT-6.2 Astraから据え置き：入力8ドル／キャッシュ入力0.40ドル／出力40ドル（いずれも100万トークンあたり）</td></tr>
<tr><td>APIの速度</td><td>standard／fastの両モードで提供速度が25%向上</td></tr>
</table>
<p class="note">※日本円価格は公式未公表のため、ドル表記のみにしています。ChatGPTのプラン料金そのものは<a href="/articles/chatgpt-hajimekata.html">ChatGPTの始め方と料金プラン</a>の記事をご覧ください。</p>
<h2>GPT-6.2 Astraから何が変わった？（比較表）</h2>
<table>
<tr><th></th><th>GPT-6.2 Astra</th><th>GPT-6.3 Astra</th></tr>
<tr><td>ChatGPT（Plus／Pro／Business）の利用量</td><td>従来の枠</td><td>3倍に拡大</td></tr>
<tr><td>API料金（100万トークンあたり）</td><td>入力8ドル／出力40ドル</td><td>入力8ドル／出力40ドル（据え置き）</td></tr>
<tr><td>APIの提供速度</td><td>—</td><td>standard／fastとも25%向上</td></tr>
<tr><td>動画・音声の直接理解</td><td>—</td><td>対応（OpenAIのモデルとして初めて）</td></tr>
<tr><td>persistent mode</td><td>—</td><td>CodexとResponses APIに導入</td></tr>
</table>
<h2>新機能1：動画と音声を直接理解できる</h2>
<p>GPT-6.3 Astraは、動画の「動き」と「音」を直接理解できます。文字起こしや静止画だけでは拾えない<strong>話者の声のトーン、背景音、映像の動きと音の対応</strong>まで踏まえて答えられるのがポイントです。たとえば会議の録画を入れて雰囲気も含めて振り返る、操作動画を見せて手順をまとめてもらう、といった使い方が考えられます。</p>
<h2>新機能2：persistent mode（長時間の自律作業）</h2>
<p>CodexとResponses APIには<strong>persistent mode</strong>が導入されました。1回のリクエストで数時間から24時間超まで、自律的に作業を続けられるモードです。OpenAIの内部評価では、1問あたり最大24時間をかけた場合、数学の研究問題で78.5%（max effort時の67.3%から向上）、KernelGen 1Pで76.5%（同60.8%から向上）と発表されています。</p>
<h2>ベンチマーク（公式発表の数字）</h2>
<table>
<tr><th>評価</th><th>GPT-6.3 Astraの結果</th></tr>
<tr><td>Terminal-Bench 4.1</td><td>67.3%</td></tr>
<tr><td>Vals Code Migration v1.1</td><td>89.6%</td></tr>
<tr><td>ウェブサイト作成（855プロンプトの比較）</td><td>レビュアーは約5回中4回、GPT-6.3 Astraのサイトを好んだ</td></tr>
</table>
<h2>GPT-6.3 Astraの使い方</h2>
<p>1. <strong>ChatGPT／Codexで使う</strong>：対象プランのアカウントで、動画や音声ファイルを入れて質問するだけです（提供は順次のため、まだ表示されない場合があります）<br>2. <strong>開発者はAPIで使う</strong>：モデルID <code>gpt-6.3-astra</code> を指定します。音声・動画理解はResponses API／Agents APIでも利用できます<br>3. <strong>persistent modeを使う</strong>：Codexの設定から有効化します</p>
<p>月8ドルの低価格プランで何ができるかは<a href="/articles/chatgpt-go.html">ChatGPT Goとは？月8ドルのプランとPlusの違い</a>、ClaudeやGeminiとの違いは<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>で解説しています。公式発表は<a href="https://openai.com/index/introducing-gpt-6-3-astra/" target="_blank" rel="noopener">OpenAI公式「Introducing GPT-6.3 Astra」</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. GPT-6.3 Astraは無料プランで使えますか？</strong><br>A. 公式発表で案内されている提供対象はPlus／Pro／Business／Edu／Enterpriseで、無料プランでの提供は公式発表では案内されていません。</p>
<p><strong>Q. GPT-6.3 AstraのAPI料金はいくらですか？</strong><br>A. 100万トークンあたり入力8ドル、キャッシュ入力0.40ドル、出力40ドルで、GPT-6.2 Astraから据え置きです。日本円価格は公式未公表です。</p>
<p><strong>Q. GPT-6.2 Astraと比べて何が良くなりましたか？</strong><br>A. ChatGPT Plus／Pro／Businessでの利用量が3倍になり、APIの提供速度が25%向上しました。さらに動画・音声の直接理解と、長時間自律的に作業するpersistent mode（Codex／Responses API）が加わりました。</p>
""" + RELATED,
},
{
"id": "copilot-microsoft365-premium",
"cat": "定番AI比較",
"title": "Copilot Proは終了｜後継Microsoft 365 Premiumの料金月19.99ドルと無料Copilotの違い",
"desc": "Copilot Proは新規購入できなくなり、既存契約も2026年8月1日でサポート終了。後継として案内されるMicrosoft 365 Premium（月19.99ドル・年199.99ドル）の内容を、Personal月9.99ドル・Family月12.99ドル、無料のCopilotとの違いと合わせてMicrosoft公式情報で比較します。",
"body": """
<p>「Copilot Proに申し込もうとしたら見当たらない」という人向けに、<strong>Copilot Proの現状と、後継として案内されているMicrosoft 365 Premium</strong>を結論から解説します。情報はMicrosoft公式サポート「About Microsoft Copilot Pro」と、Microsoft公式の個人向けプラン比較ページ（いずれも2026年12月14日確認）に基づいています。</p>
<h2>結論：Copilot Proはもう買えない</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>新規購入</td><td>Copilot Proは購入できなくなっています</td></tr>
<tr><td>既存の契約者</td><td>解約するか、サポート終了日（2026年8月1日）まで引き続き利用可能</td></tr>
<tr><td>その後の選択肢</td><td>Copilotをたっぷり使い続けたい人向けに、Microsoft 365 Premiumが案内されています</td></tr>
</table>
<h2>Microsoft 365 個人向けプランの料金比較</h2>
<table>
<tr><th>プラン</th><th>料金（米国価格）</th><th>人数・容量</th><th>Copilot（AI）</th></tr>
<tr><td>Personal</td><td>月9.99ドル／年99.99ドル</td><td>1人・同時に5デバイス・1TB</td><td>Word／Excel／PowerPoint／Outlook／OneNoteでCopilotが使え、無料より多い利用枠</td></tr>
<tr><td>Family</td><td>月12.99ドル／年129.99ドル</td><td>1〜6人（各人5デバイスまで）・共有2TB</td><td>AI機能は契約者本人のみ</td></tr>
<tr><td>Premium</td><td>月19.99ドル／年199.99ドル</td><td>Familyの内容をすべて含む</td><td>大容量（extensive）のCopilot利用。視覚・音声・画像生成も大容量で、高度な調査・分析などのエージェント型AI機能を含む</td></tr>
</table>
<p class="note">※日本円価格は公式未公表です（本記事ではMicrosoft公式比較ページの米国価格で表示しています）。比較ページには初月・初年度の期間限定割引が表示されることがありますが、ここでは通常価格を載せています。上位のProプランもありますが、本記事では公式比較ページで料金を確認できた3プランを中心に解説します。</p>
<h2>無料のCopilotとの違いは？</h2>
<p>Copilotのチャットなどは、Microsoft 365のサブスクリプションがなくても<strong>無料で使えます</strong>（利用量などに制限あり）。有料のMicrosoft 365プランにすると利用枠が上がる、というのが公式FAQの整理です。有料プランではWord／Excel／PowerPoint／Outlook／OneNoteとあわせてCopilotが含まれます。無料枠の具体的な回数は公式で確認できなかったため、この記事では書いていません。</p>
<h2>どのプランを選べばいい？</h2>
<p>公式FAQでは、<strong>Personalは1人向け、Familyは複数人向け、PremiumはAIをたっぷり使いたい人向け</strong>（限定のCopilot機能も含む）と整理されています。フリーランスなどにはPremiumが推奨されています。</p>
<p>・<strong>ときどきCopilotに質問するだけ</strong>：まずは無料のCopilotで十分<br>
・<strong>OfficeアプリとCopilotを1人で使いたい</strong>：Personal（月9.99ドル）<br>
・<strong>Copilot Proのように仕事でAIを多く使いたい</strong>：Premium（月19.99ドル）</p>
<p>ChatGPT・Claude・Geminiなど他のAIの有料プランも月20ドル前後が中心です。違いは<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>で、お金をかけずに使えるAIは<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>で紹介しています。公式情報は<a href="https://www.microsoft.com/en-us/microsoft-365/buy/compare-all-microsoft-365-products" target="_blank" rel="noopener">Microsoft 365 個人向けプラン比較（公式・米国）</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. Copilot Proはまだ申し込めますか？</strong><br>A. 申し込めません。Copilot Proは購入できなくなっており、既存の契約者は解約するか2026年8月1日のサポート終了まで利用できます（Microsoft公式サポート）。</p>
<p><strong>Q. Microsoft 365 Premiumの料金はいくらですか？</strong><br>A. 米国価格で月19.99ドル、年199.99ドルです。日本円価格は公式未公表のため、申し込み画面の表示をご確認ください。</p>
<p><strong>Q. Copilotは無料でも使えますか？</strong><br>A. はい。サブスクリプションがなくてもCopilotのチャットなどは無料で使えます（制限あり）。有料のMicrosoft 365プランにすると利用枠が上がります。</p>
""" + RELATED,
},
{
"id": "chatgpt-skydive",
"cat": "話題のAIエージェント",
"title": "ChatGPTの新機能Skydiveとは？音声でMacを操作｜使い方・週5〜25時間の利用枠と対象プラン",
"desc": "OpenAIが2026年12月14日に発表したSkydiveを公式発表で解説。ChatGPTデスクトップアプリ（macOS）で音声や文字で指示するとAIが画面を見てクリック・入力・アプリ移動をリアルタイム実行。応答速度は従来のコンピュータ操作の17倍、対象はPro（EEA・英国・スイスを除く）とBusiness Premium、利用枠は週5〜25時間を表でまとめます。",
"body": """
<p>OpenAIは2026年12月14日、ChatGPTデスクトップアプリ（macOS）の新しいインターフェース<strong>「Skydive」</strong>を発表しました。音声または文字で指示すると、<strong>AIが画面を見ながらクリック・入力・アプリ間の移動をリアルタイムに行ってくれる</strong>機能です。この記事では、OpenAI公式発表「Meet Skydive」（2026年12月15日確認）で確認できた内容だけをまとめます。</p>
<h2>結論：Skydiveは誰が・いくらで使える？</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>発表日</td><td>2026年12月14日</td></tr>
<tr><td>使える場所</td><td>ChatGPTデスクトップアプリ（macOS）</td></tr>
<tr><td>対象プラン</td><td>Proユーザー（EEA・英国・スイスを除く全地域）と、Business Premiumユーザー（全世界）</td></tr>
<tr><td>無料プラン</td><td>公式発表の対象には含まれていません</td></tr>
<tr><td>Windows版</td><td>「近日対応予定」。具体的な日付は公式未発表</td></tr>
<tr><td>追加料金</td><td>なし。既存のChatGPTとCodexの利用枠から消費されます</td></tr>
<tr><td>利用できる時間の目安</td><td>全枠をSkydiveに使った場合、週5〜25時間（プランと速度により異なる）</td></tr>
<tr><td>速さ</td><td>応答時間は従来のコンピュータ操作と比べてDefault tierで17倍、Fastest tierで26倍</td></tr>
</table>
<p class="note">※EEA・英国・スイスのProユーザー向けの提供も「近日対応予定」とされていますが、具体的な日付は公式未発表です。</p>
<h2>Skydiveで何ができる？</h2>
<p>Skydiveでは、話しかけたり文字を入力したりするだけで、AIが<strong>あなたのMacの画面を見て、クリック・文字入力・アプリの切り替えを実際に行います</strong>。操作はリアルタイムで進むので、作業の様子を見ながら「そこじゃなくて右のボタン」のようにフィードバックしたり、途中で方向転換したりできます。</p>
<p>また、画面の上に<strong>文字・描画・注釈を重ねて表示</strong>することもできます。公式発表では、写真編集ツールでレイヤーマスクをどこでクリックすればよいかを丸で囲んで示し、使い方を教える例が紹介されています。AIに作業を任せるだけでなく、操作を教えてもらう使い方もできるのがポイントです。</p>
<h2>なぜ速い？従来のコンピュータ操作との比較</h2>
<p>これまでのChatGPTのコンピュータ操作は、<strong>スクリーンショットを撮ってモデルに送り、次の操作を決める</strong>というループで動いていました。Skydiveでは、デスクトップ全体のライブ映像をモデルへストリーミングし、音声も音声トークンとして直接モデルに入ります。基盤はGPT-6モデルファミリーで、コンピュータ操作にはGPT-6.1 Terraが使われています。</p>
<table>
<tr><th></th><th>従来のコンピュータ操作</th><th>Skydive</th></tr>
<tr><td>画面の伝え方</td><td>スクリーンショットを撮って送るループ</td><td>デスクトップ全体のライブ映像をストリーミング</td></tr>
<tr><td>音声の扱い</td><td>—</td><td>音声トークンとして直接モデルに入力</td></tr>
<tr><td>応答時間</td><td>基準（GPT-6.1 TerraのFast tier）</td><td>Default tierで17倍、Fastest tierで26倍速い</td></tr>
<tr><td>OSWorld 2.1（1タスク平均）</td><td>約11分</td><td>約2分（精度は同程度）</td></tr>
</table>
<p>公式発表では、全体として従来のChatGPTのコンピュータ操作より10倍超速いとされています。比較は同じモデル（GPT-6.1 Terra）を従来方式のFast tierで使った場合との比較です。参考値として、OSWorld 2.1のタスクを人間がこなすと平均1タスク1.6時間かかるとも示されています。</p>
<p>ただし、アプリやWebサイトの応答を待つ時間は人間と同じなので、<strong>読み込みが遅いページでは速さが制限されます</strong>。一部のアプリは操作速度に上限を設けている場合もあります。</p>
<h2>Skydiveの使い方（開始・停止の手順）</h2>
<p>1. <strong>初めて開始する</strong>：ChatGPTデスクトップアプリの左下、プロフィールの右にある新しいアイコンをクリックします<br>2. <strong>2回目以降</strong>：アプリ内のアイコン、Dockのアイコン、キーボードショートカットのどれからでも開始できます<br>3. <strong>指示する</strong>：音声または文字でやりたいことを伝え、画面上の操作を見ながら必要に応じてフィードバックします<br>4. <strong>停止する</strong>：画面上の停止ボタン、Escapeキーを2回、または開始と同じキーボードショートカットで止められます</p>
<p>操作中にマウスを動かすと<strong>ユーザーの入力が優先</strong>され、いつでも操作を取り戻せます。</p>
<h2>利用枠：週に何時間使える？（プラン別の表）</h2>
<p>Skydive自体に追加料金はなく、既存のChatGPTとCodexの利用枠から消費されます。全枠をSkydiveに使った場合の、週あたりの利用可能時間は次のとおりです。</p>
<table>
<tr><th>プラン</th><th>月額（米国価格）</th><th>Skydiveの利用可能時間（週あたり）</th></tr>
<tr><td>Pro 100</td><td>月100ドル</td><td>週5時間</td></tr>
<tr><td>Pro 200</td><td>月200ドル</td><td>週10時間</td></tr>
<tr><td>Pro 500（Default）</td><td>月500ドル</td><td>週25時間</td></tr>
<tr><td>Pro 500（Fastest）</td><td>月500ドル</td><td>週2.7時間</td></tr>
<tr><td>Business Premium</td><td>—</td><td>週5時間</td></tr>
</table>
<p class="note">※起動時は全員Default速度で、FastestはPro 500のみで使えます。日本円価格は公式未公表です。ChatGPTのプラン全体については<a href="/articles/chatgpt-hajimekata.html">ChatGPTの始め方と料金プラン</a>で解説しています。</p>
<h2>安全面と注意点</h2>
<p>・<strong>確認のための一時停止</strong>：送信やファイルの完全削除など一部の操作の前には、Skydiveが一時停止してレビューを求めます<br>
・<strong>画面や音声は保存されない</strong>：Skydiveアプリの画面画像・映像・マイク音声は保存・保持されません<br>
・<strong>例外</strong>：安全チェックで問題が検出された場合は、プロンプトや発話の文字起こし、画面内容のテキスト要約、操作記録が保持される場合があります<br>
・<strong>速さの限界</strong>：読み込みが遅いページや、操作速度に上限を設けているアプリでは速さが制限されます</p>
<p>AIに仕事を任せる「AIエージェント」の考え方は<a href="/articles/muse-shokai.html">Museとは？Metaの個人AIエージェント入門</a>でも解説しています。ChatGPTの最新モデルについては<a href="/articles/gpt-6-3-astra.html">GPT-6.3 Astraとは？利用枠3倍・動画と音声を直接理解する新モデル</a>、低価格プランは<a href="/articles/chatgpt-go.html">ChatGPT Goとは？月8ドルのプランとPlusの違い</a>をご覧ください。公式発表は<a href="https://openai.com/index/meet-skydive/" target="_blank" rel="noopener">OpenAI公式「Meet Skydive」</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. Skydiveは無料プランで使えますか？</strong><br>A. 公式発表で案内されている対象はProユーザー（EEA・英国・スイスを除く全地域）とBusiness Premiumユーザーで、無料プランは対象に含まれていません。</p>
<p><strong>Q. SkydiveはWindowsで使えますか？</strong><br>A. 現時点ではChatGPTデスクトップアプリ（macOS）向けです。Windows版は「近日対応予定」とされていますが、具体的な日付は公式未発表です。</p>
<p><strong>Q. Skydiveに追加料金はかかりますか？</strong><br>A. かかりません。既存のChatGPTとCodexの利用枠から消費されます。全枠をSkydiveに使った場合、Pro 100で週5時間、Pro 200で週10時間、Pro 500（Default）で週25時間が目安です。</p>
""" + RELATED,
},
{
"id": "gemini-agent",
"cat": "話題のAIエージェント",
"title": "Geminiの新エージェントとは？無料で使える先行4か国とGemini Liveの70超言語対応を解説",
"desc": "Googleが2026年12月14日に発表した新しいGeminiエージェントを公式ブログで解説。料金は無料、まず米国・カナダ・オーストラリア・韓国で提供開始（日本での提供時期は公式未発表）。毎朝のまとめ、Gmail・カレンダー連携、安全の仕組みと、全世界展開のGemini Live（Gemini 4 Live・70超の言語と方言）を表で整理します。",
"body": """
<p>Googleは2026年12月14日、Geminiアプリの<strong>新しい「Geminiエージェント」</strong>を発表しました。素早い質問、進行中の計画、バックグラウンドで進める用事を、<strong>1つの継続する会話（新しい「Agent」タブ）の中でまとめて扱える</strong>のが特徴です。この記事では、Google公式ブログの発表（2026年12月16日確認）で確認できた内容だけをまとめます。</p>
<h2>結論：Geminiエージェントは誰が・いくらで使える？</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>発表日</td><td>2026年12月14日</td></tr>
<tr><td>料金</td><td>無料</td></tr>
<tr><td>先行提供の国</td><td>米国・カナダ・オーストラリア・韓国の対象ユーザーから展開開始（今後数日で拡大）</td></tr>
<tr><td>日本</td><td><strong>初期対象の4か国に含まれていません。日本での提供時期は公式未発表</strong>です</td></tr>
<tr><td>その他の国</td><td>来年初めに拡大予定</td></tr>
<tr><td>対応OS</td><td>Android、iOS、Web、macOS、Windows</td></tr>
<tr><td>Gemini Liveの新エージェント機能</td><td>全世界で展開。Android／iOSで無料、新モデルGemini 4 Live搭載、70を超える言語・方言に対応</td></tr>
</table>
<p class="note">※「来年初めに拡大予定」とされている国に日本が含まれるかどうかは、公式発表では確認できていません。</p>
<h2>Geminiエージェントで何ができる？</h2>
<p>新しいGeminiエージェントは、毎朝その日の<strong>優先事項・予定の重なり・受信箱とカレンダーの重要な更新をまとめた「rundown（まとめ）」</strong>を会話の中に表示します。日中は必要なときだけ通知してくれる仕組みで、たとえば次のような場面が紹介されています。</p>
<p>・未払いの請求書の期限が近いときの警告<br>
・カレンダーの二重予約の検出<br>
・返信が必要な緊急メールのお知らせ<br>
・まだ終わっていないTo-Doの提示</p>
<p>どんなことを通知してほしいかは、<strong>自然な言葉で調整</strong>できます。</p>
<h2>Personal Intelligence：Googleアプリとつながる</h2>
<p>「Personal Intelligence」は、利用者が選んだGoogleアプリ（Gmail、カレンダー、ドライブ、フォトなど）の情報をつなぎ、予定・好み・進行中の計画を理解する仕組みです。複雑な初期設定は不要とされています。そのうえで、エージェントには次のような用事を任せられます。</p>
<table>
<tr><th>できること</th><th>内容</th></tr>
<tr><td>Gmail</td><td>返信の下書きを準備</td></tr>
<tr><td>カレンダー</td><td>予定を登録</td></tr>
<tr><td>Webリサーチ</td><td>商品や価格を調べる</td></tr>
<tr><td>買い物</td><td>商品の値下げを監視し、Google Payで安全に購入。対象商品では今後Universal Commerce Protocol（UCP）で購入が高速化される予定</td></tr>
<tr><td>電話</td><td>対象地域では、地元の店に電話して見積もりの比較、在庫の確認、予約ができる</td></tr>
<tr><td>Google Messages</td><td>Androidで近日ベータ提供。テキストの要約や返信の下書き・送信を支援</td></tr>
</table>
<p class="note">※店への電話機能は、先行提供されている対象地域での機能として紹介されています。日本で使えるかどうかは公式未発表です。</p>
<p>Geminiの有料プランで何が増えるのかは、<a href="/articles/gemini-ai-pro-ryoukin.html">Geminiの有料プラン『Google AI Pro』とは？料金月19.99ドル・無料版との違い</a>で解説しています。</p>
<h2>安全性：勝手に送信・購入しない仕組み</h2>
<p>・<strong>進捗の確認</strong>：Activityでいつでも作業の進み具合を確認でき、自分で画面操作を引き継げます<br>
・<strong>重要な操作は承認制</strong>：メッセージの送信や購入などは、音声または1タップでの承認が必要です<br>
・<strong>分離された環境で実行</strong>：バックグラウンドのWeb作業は、Google CloudのAgent Compute Engineによる、ハードウェアで分離された専用の仮想マシン内で行われます<br>
・<strong>プライバシー設定</strong>：履歴と接続するアプリは、プライバシー設定で個別に管理できます</p>
<h2>Gemini Liveの新エージェント機能（全世界で展開）</h2>
<p>先行4か国限定のGeminiエージェントとは別に、音声で会話する<strong>Gemini Live</strong>にもエージェント機能が加わりました。こちらは全世界で展開され、<strong>Android／iOSで無料</strong>、新モデル<strong>Gemini 4 Live</strong>を搭載し、<strong>70を超える言語・方言</strong>に対応します。</p>
<table>
<tr><th>機能</th><th>公式で紹介されている例</th></tr>
<tr><td>見せたものを整理して行動に</td><td>カメラや画面共有で見せたものを整理。店の商品をスキャンしてウィッシュリスト化、収納棚を撮影してGoogleスプレッドシートで在庫化、オンラインの商品比較をGoogleドキュメントに保存</td></tr>
<tr><td>並行して頼める</td><td>話しながら複数の用事を同時に依頼でき、途中で方向転換も可能</td></tr>
<tr><td>終わった後も作業が続く</td><td>Liveの通話を終えた後もバックグラウンドで作業が続き、ドキュメント・下書きメール・リサーチができたら通知</td></tr>
</table>
<h2>使い方</h2>
<p>1. <strong>Geminiエージェント</strong>：Geminiアプリの左メニューから新しい「Agent」タブを選びます（対象国のみ）<br>
2. <strong>Gemini Live</strong>：GeminiアプリのLiveアイコンをタップします</p>
<p>ChatGPT・Claudeとの違いは<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>、0円で使えるAIをまとめて知りたい人は<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>をご覧ください。公式発表は<a href="https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/" target="_blank" rel="noopener">Google公式ブログ「new Gemini agent」</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. Geminiエージェントは日本で使えますか？</strong><br>A. 初期の提供対象は米国・カナダ・オーストラリア・韓国の4か国で、日本は含まれていません。その他の国へは来年初めに拡大予定とされていますが、日本での提供時期は公式未発表です。</p>
<p><strong>Q. Geminiエージェントの料金はいくらですか？</strong><br>A. 無料です。Android、iOS、Web、macOS、Windowsで、対象国の対象ユーザーから順に提供されます。</p>
<p><strong>Q. Gemini Liveの新機能は誰でも使えますか？</strong><br>A. Gemini Liveの新しいエージェント機能は全世界で展開され、Android／iOSで無料です。新モデルGemini 4 Liveを搭載し、70を超える言語・方言に対応しています。</p>
""" + RELATED,
},
{
"id": "ai-search-hikaku",
"cat": "AI検索",
"title": "AI検索おすすめ比較｜PerplexityはPro年払い月17ドル・無料でも出典付きで調べられる3ツールの料金",
"desc": "AI検索・調べものツールをPerplexity・ChatGPT・Geminiの3つで比較。Perplexityは無料でも出典付きの検索が使え、Proは年払い時月17ドル、Maxは年払い時月167ドル。ChatGPTはGo月8ドル・Plus月20ドル、GeminiのGoogle AI Proは月19.99ドル。公式情報の料金表と目的別の選び方を解説します。",
"body": """
<p>「AIで調べものをしたいけど、答えが本当に正しいか確認したい」という人向けに、<strong>AI検索・調べもの向けの3ツール（Perplexity・ChatGPT・Gemini）を料金と使い方の違いで比較</strong>します。料金はすべて公式情報で確認できた数字だけを載せています（日本円価格は各社とも公式未公表のため米ドル表記です）。</p>
<h2>結論：AI検索3ツールの料金比較表</h2>
<table>
<tr><th></th><th>Perplexity</th><th>ChatGPT</th><th>Gemini（Google）</th></tr>
<tr><td>タイプ</td><td>出典付きのAI検索専用型</td><td>汎用チャットの中でWeb検索も使える汎用型</td><td>Google検索・Googleアプリと連携する調べもの型</td></tr>
<tr><td>無料プラン</td><td>あり（0ドル）。基本検索は実質無制限で出典付き</td><td>あり（0ドル）</td><td>あり</td></tr>
<tr><td>主な有料プラン</td><td>Pro 年払い時 月17ドル／Max 年払い時 月167ドル</td><td>Go 月8ドル／Plus 月20ドル（米国価格）</td><td>Google AI Pro 月19.99ドル（米国価格）</td></tr>
<tr><td>向いている人</td><td>出典を必ず確認したい調べもの</td><td>文章作成や相談もまとめてしたい人</td><td>Googleアプリと連携したい人・音声で調べものをしたい人</td></tr>
</table>
<p class="note">※Perplexityの料金ページの表示は、いずれも年払いにした場合の月額換算です。日本円価格は3ツールとも公式未公表のため、実際の請求額は申し込み画面でご確認ください。</p>
<h2>Perplexity：すべての回答に出典が付くAI検索</h2>
<p>Perplexityは、<strong>すべての回答にインラインの引用（出典）が付き、主張の根拠を自分で確認できる</strong>のが最大の特徴です。GPT-6.2 Sol、Gemini 4 Neon、Gemini 4 Hydrogen、Claude Sonnet 5.5、Kimi K3、GLM 5.3など複数のトップAIモデルから、タスクに合うモデルを自動で選んでくれます（Pro以上は自分でモデルを選択可能）。Computerにアプリやドキュメントの作成を依頼することもできます。</p>
<table>
<tr><th>プラン</th><th>料金（公式表示）</th><th>主な内容</th></tr>
<tr><td>Free</td><td>0ドル</td><td>基本検索は実質無制限で出典付き。Pro Searchは1日3回まで、Researchは月1回まで</td></tr>
<tr><td>Pro</td><td>年払い時 月17ドル</td><td>モデル選択、Deep Research、ファイル・アプリ作成、画像生成、限定の動画生成、Computerの週次利用枠、4,000ボーナス・クレジット</td></tr>
<tr><td>Max</td><td>年払い時 月167ドル</td><td>Proの内容に加えて、月10,000 Computerクレジット、35,000ボーナス・クレジット、最高の利用枠、上位推論モデル、優先サポート、新製品への早期アクセス</td></tr>
</table>
<p class="note">※プランの内容はPerplexity公式ヘルプのプラン表（2026年12月15日時点）、料金は公式料金ページ（2026年12月16日確認）に基づきます。月払い時の料金は本記事では確認できていないため記載していません。</p>
<h2>ChatGPT：調べものも文章作成も1つで</h2>
<p>ChatGPTは汎用のAIチャットで、その中でWeb検索も使えます。調べた内容をもとに文章をまとめたり、相談したりまで1つのアプリで済ませたい人に向いています。料金はFree 0ドル、Go 月8ドル、Plus 月20ドル（米国価格）です。検索機能だけの細かい回数制限は公式で確認できていないため、本記事では記載していません。プランの違いは<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>でも比べています。</p>
<h2>Gemini：Googleアプリ連携と音声で調べもの</h2>
<p>GeminiはGoogleのAIで、Google検索やGmail・カレンダーなどのGoogleアプリと連携した調べものに向いています。無料版があり、有料のGoogle AI Proは月19.99ドル（米国価格）です。2026年12月に発表されたGemini Liveの新しいエージェント機能は、Android／iOSで無料・全世界で展開され、70を超える言語・方言に対応しています。くわしくは<a href="/articles/gemini-agent.html">Geminiの新エージェントとは？無料で使える先行4か国とGemini Liveの70超言語対応を解説</a>をご覧ください。検索回数などの細かい数字は公式で確認できていないため記載していません。</p>
<h2>目的別：AI検索の選び方</h2>
<p>・<strong>出典を必ず確認したい調べもの → Perplexity</strong>：回答ごとに出典が付くので、ニュースや仕様の確認など「根拠が大事」な調べものに向いています。まずは無料プランで十分試せます<br>
・<strong>文章作成や相談もまとめて → ChatGPT</strong>：調べた内容をそのまま文章にしたり、続けて相談したりしたい人向けです<br>
・<strong>Googleアプリと連携・音声で調べもの → Gemini</strong>：Gmailやカレンダーと組み合わせたい人、話しかけて調べたい人向けです</p>
<p>3ツールとも無料で始められるので、同じ質問を投げて答えと出典の出し方を比べてみるのがおすすめです。0円で使えるAIをまとめて知りたい人は<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>も参考にしてください。料金は<a href="https://www.perplexity.ai/pro" target="_blank" rel="noopener">Perplexity公式の料金ページ</a>でも確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. Perplexityは無料で使えますか？</strong><br>A. はい。Freeプラン（0ドル）でも基本検索は実質無制限で、回答には出典が付きます。ただしPro Searchは1日3回まで、Researchは月1回までです。</p>
<p><strong>Q. Perplexity Proの料金はいくらですか？</strong><br>A. 公式料金ページの表示は年払い時で月17ドルです。上位のMaxは年払い時で月167ドルです。日本円価格は公式未公表のため、申し込み画面でご確認ください。</p>
<p><strong>Q. AI検索とChatGPTはどう使い分ければいいですか？</strong><br>A. 回答の根拠（出典）を必ず確認したい調べものはPerplexity、調べた内容をもとに文章作成や相談までしたいならChatGPTが目安です。Googleアプリと連携したい場合や音声で調べたい場合はGeminiも候補になります。</p>
""" + RELATED,
},
{
"id": "lyria-4",
"cat": "AI音楽生成",
"title": "Lyria 4とは？Googleの音楽生成AIの使い方・料金｜最長5分の曲を部分編集できる新モデル",
"desc": "Google DeepMindが2026年12月15日に発表した音楽生成AI「Lyria 4」を公式情報で解説。生成前に曲の構成を計画し、自分の録音を土台に作れて、気になるセクションやステムだけを直せます。Gemini APIでは1リクエスト0.10ドルで無料枠なし。Flow Musicで利用が始まり、提供先と始め方を表で整理します。",
"body": """
<p>「AIで曲を作ってみたい」「自分の演奏や鼻歌をもとに曲にしたい」という人向けに、Googleの新しい音楽生成AI<strong>「Lyria 4」</strong>を結論から紹介します。Lyria 4は、<strong>曲の構成を先に計画してから作り、自分の録音を土台にでき、あとから一部のセクションや楽器だけを直せる</strong>音楽生成AIです。今すぐ使える場所は<strong>Google Flow Music</strong>で、開発者向けのGemini APIの料金は<strong>1リクエスト0.10ドル（無料枠なし）</strong>です。この記事では、Google DeepMind公式ブログとGemini API公式料金ページ（2026年12月17日確認）で確認できた内容だけをまとめます。</p>
<h2>結論：Lyria 4の料金と使える場所</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>発表</td><td>2026年12月15日（Google DeepMind公式ブログ）</td></tr>
<tr><td>位置づけ</td><td>Googleの最新音楽生成モデル。「スタジオの共同制作者」のように使える</td></tr>
<tr><td>曲の長さ・音質</td><td>45秒〜5分、48kHz</td></tr>
<tr><td>Google Flow Music</td><td>利用開始済み。自分の録音の持ち込み、会話での構成づくり、ステム／セクション編集、DAWへの書き出しに対応</td></tr>
<tr><td>Gemini API／Google AI Studio</td><td>AI StudioのMusic Playgroundで利用可能。APIのアップロードは楽器のみ対応（ボーカルは近日対応）</td></tr>
<tr><td>Gemini APIの料金</td><td><strong>1リクエスト0.10ドル。無料枠なし（有料ティアのみ）</strong>。日本円価格は公式未公表</td></tr>
<tr><td>Gemini for business</td><td>API経由でプライベートプレビュー</td></tr>
<tr><td>Geminiアプリ</td><td>対象のGoogle AI Ultra契約者向けに早期プレビュー（編集機能と対象拡大は今後数か月）</td></tr>
<tr><td>YouTube Dream Track</td><td>Shortsで展開中、YouTube Studioは近日</td></tr>
</table>
<p class="note">※Flow MusicやGeminiアプリでの利用料金は、公式発表に明記がありません。最新の条件は各サービスの公式サイトでご確認ください。</p>
<h2>Lyria 4でできること</h2>
<p>Googleは、Flow Musicの発表記事でLyria 4を<strong>「音楽版のNano Banana」</strong>と表現しています。画像の一部だけを直せる<a href="/articles/nano-banana-3.html">Nano Banana 3</a>のように、曲全体を作り直さずに気になるところだけを直せるのが大きな特徴です。</p>
<table>
<tr><th>機能</th><th>内容</th></tr>
<tr><td>曲の計画</td><td>生成する前に、タイムスタンプ付きの曲構成表（イントロ／ビルドアップ／バース／コーラス／ブリッジ／アウトロ）を作成。各パートのBPM・楽器・スタイル・歌詞まで決めてから曲にします</td></tr>
<tr><td>自分の録音が起点</td><td>ドラムパターン、ギターリフ、シンセライン、ボーカルなどの単一パート（ステム）をアップロードし、その周りに楽器や歌を重ねられます。鼻歌のメロディや5〜20秒のスタイルクリップも土台にでき、鼻歌を楽器の音に変えることもできます</td></tr>
<tr><td>部分編集</td><td>曲の一部の時間範囲だけ、歌詞や楽器のフレーズを直せます（ほかの部分はそのまま）</td></tr>
<tr><td>ステム編集</td><td>ステム（パートごとの音）の抽出・差し替え・再編曲ができます</td></tr>
<tr><td>カバー・ジャンル変更</td><td>ボーカルを残したままカバーを作ったり、曲全体のジャンルを変えたりできます</td></tr>
<tr><td>歌詞と翻訳</td><td>歌詞の翻訳は英語・スペイン語・フランス語・イタリア語・ポルトガル語・日本語に対応し、歌い手の声質・メロディ・リズムを保ったまま訳せます</td></tr>
</table>
<p>画像を作るAIの料金や無料枠を知りたい人は<a href="/articles/gazou-seisei-ai-hikaku.html">画像生成AIおすすめ比較</a>もあわせてどうぞ。</p>
<h2>料金：APIは1リクエスト0.10ドル、無料枠はなし</h2>
<p>Gemini APIの公式料金ページでは、Lyria 4は<strong>1リクエスト0.10ドル</strong>です。<strong>無料枠（Free Tier）はなく、有料ティアのみ</strong>で使えます。部分編集などの<strong>編集ターンも1回ごとに1リクエストとして課金</strong>され、安全フィルタでブロックされたリクエストは課金されません。</p>
<table>
<tr><th>モデル</th><th>Gemini APIの料金</th><th>無料枠</th></tr>
<tr><td>Lyria 4</td><td>1リクエスト0.10ドル</td><td>なし（有料ティアのみ）</td></tr>
<tr><td>Lyria 3.5（旧モデル）</td><td>1曲0.08ドル</td><td>本記事では未確認</td></tr>
</table>
<p class="note">※日本円価格は公式未公表のため米ドル表記です。Flow MusicやGeminiアプリなどアプリから使う場合の料金は公式発表に明記がないため、各サービスの公式サイトでご確認ください。</p>
<p>無料で使えるAIを探している人は<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>も参考にしてください（Lyria 4のAPIには無料枠がない点にご注意ください）。</p>
<h2>使い方：どこから始めるか</h2>
<p>1. <strong>Google Flow Music</strong>：すでに利用が始まっている入口です。自分の録音を持ち込み、会話で曲の構成を誘導しながら作り、ステムやセクション単位で直して、DAW（音楽制作ソフト）へ書き出せます<br>
2. <strong>Google AI StudioのMusic Playground</strong>：Gemini APIとあわせて提供される、開発者向けの入口です。APIでアップロードできるのは現時点では楽器のみで、ボーカルは近日対応予定です（APIは1リクエスト0.10ドル）<br>
3. <strong>Geminiアプリ（早期プレビュー）</strong>：対象のGoogle AI Ultra契約者向けの早期プレビューです。編集機能と対象の拡大は今後数か月で予定されています<br>
4. <strong>YouTube Dream Track</strong>：YouTube Shortsで展開中で、YouTube Studioへの対応は近日予定です</p>
<p>Geminiアプリの最新の動きは<a href="/articles/gemini-agent.html">Geminiの新エージェントとは？</a>でも解説しています。</p>
<h2>注意点と限界</h2>
<p>・<strong>公式が認める限界</strong>：音が密に重なったミックスの中でのごく短い部分修正、細かいミキシング調整、複雑な拍子の変更、一部の言語での歌詞の発音は、まだ改善中とされています<br>
・<strong>SynthID透かし</strong>：生成・編集されたすべてのトラックに、聞き取れないSynthIDの音声透かしが入ります。Geminiアプリの音声検証やSynthID検出ポータルで確認できます<br>
・<strong>アーティスト名を入れた場合</strong>：プロンプトにアーティスト名を入れても、幅広いインスピレーションとして扱われ、既存の作品と照合するフィルタがかかります</p>
<p>公式発表は<a href="https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/" target="_blank" rel="noopener">Google DeepMind公式ブログ「Lyria 4」</a>、API料金は<a href="https://ai.google.dev/gemini-api/docs/pricing" target="_blank" rel="noopener">Gemini API公式料金ページ</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. Lyria 4は無料で使えますか？</strong><br>A. Gemini APIには無料枠がなく、有料ティアのみで1リクエスト0.10ドルです。Flow MusicやGeminiアプリなどアプリから使う場合の料金は公式発表に明記がないため、各サービスの公式サイトでご確認ください。</p>
<p><strong>Q. 日本語の歌詞は作れますか？翻訳できますか？</strong><br>A. 歌詞の翻訳は英語・スペイン語・フランス語・イタリア語・ポルトガル語・日本語に対応しており、歌い手の声質・メロディ・リズムを保ったまま訳せます。なお、一部の言語では歌詞の発音がまだ改善中とされています。</p>
<p><strong>Q. 作れる曲の長さと音質は？</strong><br>A. 曲の長さは45秒〜5分、音質は48kHzです。</p>
""" + RELATED,
},
{
"id": "muse-video-2",
"cat": "AI動画生成",
"title": "Muse Video 2とは？最大30秒・音声付き動画を作れるMetaの新AIの使い方とImage 2",
"desc": "Metaが2026年12月16日に発表した動画生成AI「Muse Video 2」と画像生成AI「Muse Image 2」を公式情報で解説。1クリップ最大30秒・画面に同期した音声付きで、複数シーンをつないだ物語動画やクリップの延長ができます。Instagram・Edits・WhatsApp・Messengerでの展開、料金と日本での提供範囲が公式未明示である点も整理します。",
"body": """
<p>「AIで音声付きの短い動画を作りたい」「InstagramやWhatsAppで使えるMetaの新しいAIが気になる」という人向けに、Metaの新しい動画生成AI<strong>「Muse Video 2」</strong>と画像生成AI<strong>「Muse Image 2」</strong>を結論から紹介します。Muse Video 2は、<strong>1クリップ最大30秒・画面に同期した音声付き</strong>の動画を作れ、1回の依頼から複数シーンをつないだ長めの物語動画にもできます。この記事では、Meta公式ニュースルームの発表「Tell Your Story With New Muse Image and Video Features」（2026年12月16日発表、12月17日更新）で確認できた内容だけをまとめます。</p>
<h2>結論：Muse Video 2とMuse Image 2の概要</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>提供元</td><td>Meta</td></tr>
<tr><td>発表</td><td>2026年12月16日（Meta公式ニュースルーム、12月17日更新）</td></tr>
<tr><td>Muse Video 2</td><td>1クリップ最大30秒、画面に同期した音声付き。複数シーンのクリップを作ってつなげ、長めの物語動画にできる</td></tr>
<tr><td>Muse Image 2</td><td>MuseとMeta AIの画像生成・編集を強化。ポートレート、商品、ポスター、場所、イラストをよりリアルに</td></tr>
<tr><td>使える場所</td><td>Muse、Meta AI。Instagram、Edits、WhatsApp、Messengerで順次強化中。開発者はMeta Model APIとMuse Code経由</td></tr>
<tr><td>透かし</td><td>生成した画像・動画にはAI生成を示す見えない透かし「Content Seal」が入る</td></tr>
<tr><td>料金</td><td><strong>公式発表では明示されていません</strong></td></tr>
<tr><td>日本での提供範囲</td><td><strong>公式発表では明示されていません</strong></td></tr>
</table>
<p class="note">※料金と日本での提供範囲は公式発表に記載がないため、無料・有料のどちらとも断定していません。最新の条件はMeta公式の案内でご確認ください。</p>
<h2>Muse Video 2でできること</h2>
<table>
<tr><th>機能</th><th>内容</th></tr>
<tr><td>最大30秒・音声付きクリップ</td><td>個別のクリップは最大30秒で、画面の動きに同期した音声が付きます</td></tr>
<tr><td>複数シーンの物語動画</td><td>1回の依頼から複数シーンのクリップを作り、つなげて長めの物語動画にできます</td></tr>
<tr><td>クリップの延長</td><td>動き・照明・音声を引き継いだまま、続きの映像を新しく生成できます</td></tr>
<tr><td>参照による一貫性</td><td>新しいシーンを作るときに画像や動画を参照として渡し、キャラクターやスタイルをそろえられます</td></tr>
<tr><td>画像から始める</td><td>スタイルの起点として画像から動画づくりを始められます</td></tr>
<tr><td>Ideasタブ</td><td>プリセットや着想（アイデア）を一覧で見られます</td></tr>
</table>
<p>MuseそのものについてはMuseの基本を解説した<a href="/articles/muse-shokai.html">Museとは？ChatGPTとの違い・始め方と招待コード</a>をご覧ください。</p>
<h2>Muse Image 2：画像の生成・編集と動画のキーフレーム指示</h2>
<p>Muse Image 2は、MuseとMeta AIの画像生成・編集を強化するモデルです。<strong>ポートレート、商品、ポスター、場所、イラスト</strong>をよりリアルに作れるようになりました。</p>
<p>動画づくりと組み合わせると、<strong>動画の編集中にキーフレームを選び、特定のタイムスタンプに対して変更を指示</strong>できます。公式発表の例では「ここは照明を暖かくして、そのあと部屋のワイドショットに切り替えて」のように、場面ごとに言葉で直しを頼めます。</p>
<p>ほかの画像生成AIと料金や無料枠を比べたい人は<a href="/articles/gazou-seisei-ai-hikaku.html">画像生成AIおすすめ比較</a>、Googleの画像AIは<a href="/articles/nano-banana-3.html">Nano Banana 3とは？</a>も参考にしてください。</p>
<h2>どこで使える？アプリ別の展開</h2>
<table>
<tr><th>アプリ・入口</th><th>公式発表の内容</th></tr>
<tr><td>Muse／Meta AI</td><td>Muse Video 2での動画生成、Muse Image 2での画像生成・編集</td></tr>
<tr><td>Instagram</td><td>写真を短いスタイル付き動画にする新しい動画エフェクト（ストーリー向け）</td></tr>
<tr><td>Edits</td><td>新しいエフェクト</td></tr>
<tr><td>WhatsApp／Messenger／InstagramのDirect</td><td>Meta AIチャット内での画像生成・編集を強化</td></tr>
<tr><td>広告主向け</td><td>Meta Advantage+クリエイティブの画像生成と、Ads Creative Studioの動画生成をこれらのモデルが担当</td></tr>
<tr><td>開発者向け</td><td>Meta Model APIとMuse Code経由で利用可能</td></tr>
</table>
<p class="note">※各アプリでは「順次強化中」とされており、日本で今すぐ使えるかどうかは公式発表に明示がありません。</p>
<h2>使い方：Muse Video 2で動画を作る流れ</h2>
<p>1. <strong>起点を決める</strong>：テキストで依頼するか、スタイルの起点にしたい画像から始めます。迷ったらIdeasタブでプリセットや着想を探します<br>
2. <strong>シーンを作る</strong>：1回の依頼で複数シーンのクリップ（各最大30秒・音声付き）を作り、つなげて物語にします<br>
3. <strong>続きを伸ばす</strong>：気に入ったクリップは、動き・照明・音声を引き継いで延長できます<br>
4. <strong>一貫性を保つ</strong>：新しいシーンでは画像や動画を参照として渡し、キャラクターやスタイルをそろえます<br>
5. <strong>細部を直す</strong>：キーフレームを選んで、特定のタイムスタンプに「照明を暖かく」などの変更を指示します</p>
<p>クリエイターや中小企業は、これらの機能を広告やコンテンツ制作に使えます。動画に合わせるBGMをAIで作りたい人は<a href="/articles/lyria-4.html">Lyria 4とは？Googleの音楽生成AI</a>、プレゼン資料をAIで作りたい人は<a href="/articles/ai-slide-hikaku.html">AIスライド作成ツール比較</a>もあわせてどうぞ。</p>
<h2>注意点：透かしと料金・提供範囲</h2>
<p>・<strong>Content Seal（見えない透かし）</strong>：MuseまたはMeta AIで生成した画像・動画には、AI生成であることを示す見えない透かし技術Content Sealが入ります<br>
・<strong>料金</strong>：公式発表では明示されていません。無料・有料のどちらとも断定できないため、利用前にアプリ内の案内をご確認ください<br>
・<strong>日本での提供範囲</strong>：公式発表では明示されていません。Instagram・Edits・WhatsApp・Messengerでも「順次強化中」とされています</p>
<p>公式発表は<a href="https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/amp/" target="_blank" rel="noopener">Meta公式ニュースルーム</a>の「Tell Your Story With New Muse Image and Video Features」で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. Muse Video 2は無料で使えますか？</strong><br>A. 料金は公式発表では明示されていません。無料とも有料とも断定できないため、MuseやMeta AIのアプリ内の案内をご確認ください。</p>
<p><strong>Q. Muse Video 2で作れる動画の長さは？</strong><br>A. 個別のクリップは最大30秒で、画面に同期した音声が付きます。1回の依頼から複数シーンのクリップを作ってつなげれば、より長い物語動画にできます。クリップの延長も可能です。</p>
<p><strong>Q. AIで作った動画だと分かるようになっていますか？</strong><br>A. はい。MuseまたはMeta AIで生成した画像・動画には、AI生成と示すための見えない透かし技術「Content Seal」が入ります。</p>
""" + RELATED,
},
{
"id": "claude-outlook",
"cat": "定番AI比較",
"title": "Claude for Outlookとは？使い方と料金｜有料プラン全般で正式版になりメール要約・返信下書きができる",
"desc": "AnthropicのOutlook向けアドイン「Claude for Outlook」がパブリックベータを終了し正式版に。未読メールの仕分け、長いスレッドの要約、自分の文体での返信下書き（自動送信なし）ができます。対象はPro・Max・Team・Enterpriseの有料プランで無料プランは対象外。対応環境・始め方・料金を公式情報で解説します。",
"body": """
<p>「Outlookのメール処理をAIで楽にしたい」という人向けに、Anthropicの<strong>「Claude for Outlook」</strong>を結論から紹介します。Claude for Outlookは、Outlookの中で<strong>未読メールの仕分け・長いスレッドの要約・返信の下書き作成</strong>ができるClaudeのアドインです。パブリックベータを終了して<strong>正式版</strong>になり、<strong>Claudeの全ての有料プランで利用可能</strong>です。この記事では、Anthropic公式のchangelog「Claude for Outlook is now generally available」と公式ドキュメント「Use Claude for Outlook」で確認できた内容だけをまとめます。</p>
<h2>結論：Claude for Outlookの概要</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>提供元</td><td>Anthropic</td></tr>
<tr><td>提供状況</td><td>パブリックベータを終了し正式版（GA）</td></tr>
<tr><td>対象プラン</td><td>Pro／Max／Team／Enterprise（全ての有料プラン）。<strong>無料プランでは利用不可</strong></td></tr>
<tr><td>できること</td><td>未読メールの仕分け（トリアージ）、長いスレッドの要約、返信の下書き作成、自分の文体の学習</td></tr>
<tr><td>送信</td><td>自動送信はしない。下書きは作成画面に下書きのまま残る</td></tr>
<tr><td>入手方法</td><td>Microsoft Marketplaceからインストール</td></tr>
<tr><td>アドイン単体の料金</td><td>公式に案内なし（有料プランで使える機能）</td></tr>
</table>
<p>これでExcel・PowerPoint・Word・Outlookの<strong>4つのMicrosoft 365向けClaudeアドインがすべて正式版</strong>になりました。</p>
<h2>Claude for Outlookでできること</h2>
<table>
<tr><th>機能</th><th>内容</th></tr>
<tr><td>未読メールの仕分け</td><td>たまった未読メールをトリアージし、どれから対応するか整理できます</td></tr>
<tr><td>スレッドの要約</td><td>やり取りが長く続いたメールスレッドを要約できます</td></tr>
<tr><td>返信の下書き</td><td>返信文の下書きを作成します。<strong>自動では送信されず</strong>、作成画面に下書きとして残るので、自分で確認してから送れます</td></tr>
<tr><td>自分の文体を学習</td><td>自分の書き方を学習させ、自分らしい文体で下書きを作らせることができます</td></tr>
</table>
<h2>料金：Claudeの有料プランで使える</h2>
<p>Claude for Outlookのアドイン単体の料金は公式に案内されていません。<strong>Claudeの有料プランに含まれて使える機能</strong>と考えてください。Claudeの料金（claude.com/pricing、2026年12月8日確認）は次のとおりです。</p>
<table>
<tr><th>プラン</th><th>料金</th><th>Claude for Outlook</th></tr>
<tr><td>Free</td><td>0ドル</td><td>利用不可</td></tr>
<tr><td>Pro</td><td>月20ドル（年払い換算 月17ドル）</td><td>利用可能</td></tr>
<tr><td>Max</td><td>月100ドルから</td><td>利用可能</td></tr>
<tr><td>Team／Enterprise</td><td>本記事では未記載（公式サイトで確認）</td><td>利用可能</td></tr>
</table>
<p class="note">※金額は米ドル表記です。プランごとの違いや日本円での注意点は<a href="/articles/claude-ryoukin.html">Claudeの料金プラン解説</a>をご覧ください。</p>
<h2>対応環境：使えるOutlookと条件</h2>
<table>
<tr><th>Outlook</th><th>条件</th></tr>
<tr><td>Outlook on the web</td><td>メールボックスがExchange Online上にあること</td></tr>
<tr><td>新しいOutlook／クラシックOutlook（Windows）</td><td>Microsoft 365サブスクリプションが必要。メールボックスがExchange Online上にあること</td></tr>
<tr><td>Outlook on Mac</td><td>Microsoft 365サブスクリプションが必要。macOS 13.3以降。メールボックスがExchange Online上にあること</td></tr>
</table>
<p class="note">※すべてのクライアントで、メールボックスがExchange Online上にあることが必要です。</p>
<h2>使い方：始め方</h2>
<p>1. <strong>Claudeの有料プラン（Pro／Max／Team／Enterprise）を用意する</strong>：無料プランでは使えません<br>
2. <strong>Microsoft Marketplaceからインストールする</strong>：インストール・権限・管理者同意の扱いはベータ時と同じです<br>
3. <strong>Outlookでメールを開いて依頼する</strong>：未読の仕分け、スレッドの要約、返信の下書きなどを頼みます。下書きは作成画面に残るので、内容を確認してから自分で送信します</p>
<p>すでにベータ版を使っている人は、<strong>何もする必要はありません</strong>。</p>
<p>Microsoft 365でAIを使う選択肢としては、Microsoft純正の<a href="/articles/copilot-microsoft365-premium.html">Copilot（Microsoft 365）の解説</a>もあります。ChatGPT・Geminiとの違いは<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>で比べています。公式情報は<a href="https://claude.com/changelog/claude-for-outlook-generally-available" target="_blank" rel="noopener">Claude公式changelog</a>と<a href="https://claude.com/docs/office-agents/outlook" target="_blank" rel="noopener">Claude公式ドキュメント（Claude for Outlook）</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. Claude for Outlookは無料プランで使えますか？</strong><br>A. 使えません。対象はPro・Max・Team・Enterpriseの有料プランです。アドイン単体の料金は公式に案内されておらず、有料プランで使える機能として提供されています。</p>
<p><strong>Q. Claudeが勝手にメールを送信することはありますか？</strong><br>A. ありません。返信は下書きとして作成画面に残るだけで、自動送信はされません。内容を確認してから自分で送信します。</p>
<p><strong>Q. Macでも使えますか？</strong><br>A. Outlook on Macに対応しています（macOS 13.3以降、Microsoft 365サブスクリプションが必要）。ただし、どのクライアントでもメールボックスがExchange Online上にあることが条件です。</p>
""" + RELATED,
},
{
"id": "gpt-live-1-2",
"cat": "ChatGPT入門",
"title": "GPT-Live-1.2とは？ChatGPTの音声がカメラで見える新機能｜41の声とライブ動画の使い方",
"desc": "OpenAIの新しい音声モデルGPT-Live-1.2は、聞く・話す・見るを同時にこなす全二重動画対応モデル。Plus（月20ドル）以上でライブ動画と画面共有が使え、Free・GoはGPT-Live-1.2 Quipがデフォルト。41の声・11言語、プラン別の違い、使い方、注意点を公式情報で解説します。",
"body": """
<p>「ChatGPTと話しながら、カメラで見ているものも一緒に分かってほしい」という人向けに、OpenAIの新しい音声モデル<strong>「GPT-Live-1.2」</strong>を結論から紹介します。この記事は、OpenAI公式発表「Introducing GPT-Live-1.2」（2026年12月18日発表）で確認できた内容だけをまとめています。</p>
<h2>結論：GPT-Live-1.2とは？</h2>
<p>GPT-Live-1.2は、OpenAIが<strong>最も賢く自然</strong>とする音声モデルです。<strong>全二重（full-duplex）動画にネイティブ対応</strong>しており、ChatGPTが<strong>聞く・話す・見るを同時に</strong>こなせます。スマホのカメラに映したものや画面を見せながら、声で会話できるのが大きな特徴です。</p>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>提供元</td><td>OpenAI</td></tr>
<tr><td>発表日</td><td>2026年12月18日</td></tr>
<tr><td>特徴</td><td>全二重動画にネイティブ対応。聞く・話す・見るを同時にできる</td></tr>
<tr><td>声の数（ChatGPT）</td><td>新しい声15種類を追加し、合計41の声・11言語</td></tr>
<tr><td>ライブ動画・画面共有</td><td>iOS／AndroidのChatGPTで、Plus／Pro／Business／Enterprise向け</td></tr>
<tr><td>開発者向け</td><td>OpenAI APIでも利用可（全二重動画対応、新しい声10種類を追加し合計40の声）</td></tr>
<tr><td>新料金</td><td>GPT-Live-1.2自体の新しい料金は公式発表なし</td></tr>
</table>
<p>なお、従来の<strong>Advanced Voiceは今月上旬に終了</strong>しています。</p>
<h2>プラン別：使える機能の比較</h2>
<p>GPT-Live-1.2自体の新しい料金は、この発表では示されていません。使うにはChatGPTのプランが必要で、<strong>ライブ動画はPlus（月20ドル）以上が対象</strong>、<strong>Free／GoはGPT-Live-1.2 Quip</strong>がデフォルトの音声モデルです。</p>
<table>
<tr><th>プラン</th><th>デフォルトの音声モデル</th><th>ライブ動画・画面共有（iOS／Android）</th></tr>
<tr><td>Free（無料）</td><td>GPT-Live-1.2 Quip</td><td>対象外</td></tr>
<tr><td>Go</td><td>GPT-Live-1.2 Quip</td><td>対象外</td></tr>
<tr><td>Plus（月20ドル）</td><td>GPT-Live-1.2</td><td>利用可能</td></tr>
<tr><td>Pro</td><td>GPT-Live-1.2</td><td>利用可能</td></tr>
<tr><td>Business／Enterprise</td><td>GPT-Live-1.2</td><td>利用可能</td></tr>
</table>
<p class="note">※金額は米ドル表記です。日本円での価格は公式に公表されていません。API料金の金額はこの記事では扱いません。各プランの料金や違いは<a href="/articles/chatgpt-hajimekata.html">ChatGPTの始め方と料金プラン</a>、Goプランについては<a href="/articles/chatgpt-go.html">ChatGPT Goとは？Plusとの違い</a>で解説しています。</p>
<h2>使い方：ライブ動画と画面共有</h2>
<p><strong>ライブ動画（カメラ）を使う</strong><br>
1. iOSまたはAndroidのChatGPTアプリで<strong>音声会話を開始</strong>する<br>
2. 画面<strong>右上の動画アイコン</strong>をタップする<br>
3. カメラに見せたいものを映しながら、声で質問する</p>
<p><strong>画面共有を使う</strong><br>
1. 音声会話を開始する<br>
2. 音声会話中に<strong>「+」メニュー</strong>を開く<br>
3. <strong>「Share screen（画面を共有）」</strong>を選ぶ</p>
<p class="note">※ライブ動画と画面共有は、iOS／AndroidのChatGPTでPlus／Pro／Business／Enterprise向けの機能です。</p>
<p>声でAIに操作を任せる使い方に興味がある人は、Macを音声で操作できる<a href="/articles/chatgpt-skydive.html">ChatGPTの新機能Skydive</a>もあわせてどうぞ。</p>
<h2>GPT-Live-1.2でできること</h2>
<p>OpenAI公式が挙げている用途例は次のとおりです。</p>
<table>
<tr><th>用途</th><th>使い方のイメージ</th></tr>
<tr><td>家具の組み立て</td><td>部品や手元をカメラに映しながら、組み立て手順を案内してもらう</td></tr>
<tr><td>海外旅行</td><td>看板やメニューを映して翻訳してもらう</td></tr>
<tr><td>家電の故障対応</td><td>故障した食洗機などを見せながら、対処の手順を案内してもらう</td></tr>
<tr><td>アプリの操作</td><td>画面を共有しながら、アプリの操作方法を案内してもらう</td></tr>
</table>
<p>性能面では、OpenAIの発表によると<strong>動画ベンチマーク5本中4本で他モデル以上か同点</strong>、<strong>音声ベンチマーク5本中4本で最高</strong>の結果でした。</p>
<p>開発者向けには、OpenAI APIでも全二重動画に対応したGPT-Live-1.2が使えます。APIでは新しい声10種類が追加されて合計40の声になり、応答の速さを調整する新パラメータ<strong>speech_eagerness</strong>も用意されています。</p>
<h2>注意点：見落としや読み間違いがある</h2>
<p>OpenAI公式も、次のような弱点があると明記しています。</p>
<p>・<strong>素早い動きを見逃す</strong>ことがある<br>
・<strong>小さい文字を読み間違える</strong>ことがある<br>
・実際は飛ばした手順を<strong>「できた」と言ってしまう</strong>場合がある</p>
<p>組み立てや修理の手順案内に使うときは、AIの「できました」をうのみにせず、自分の目でも確認しながら進めるのがおすすめです。小さい文字はカメラを近づけて映すと安心です。ChatGPT以外のAIとの違いは<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>で比べています。公式情報は<a href="https://openai.com/index/introducing-gpt-live-1-2/" target="_blank" rel="noopener">OpenAI公式発表「Introducing GPT-Live-1.2」</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. GPT-Live-1.2は無料で使えますか？</strong><br>A. 無料（Free）とGoプランでは、デフォルトの音声モデルはGPT-Live-1.2 Quipです。ライブ動画と画面共有はPlus（月20ドル）・Pro・Business・Enterprise向けです。GPT-Live-1.2自体の新しい料金は公式発表されておらず、日本円価格も公式未公表です。</p>
<p><strong>Q. 声は何種類から選べますか？</strong><br>A. ChatGPTでは新しい声15種類が追加され、合計41の声・11言語に対応しています。OpenAI APIでは新しい声10種類が追加され、合計40の声です。</p>
<p><strong>Q. パソコンでもライブ動画は使えますか？</strong><br>A. 公式発表で案内されているライブ動画と画面共有の提供先は、iOS／AndroidのChatGPTアプリです（Plus／Pro／Business／Enterprise向け）。</p>
""" + RELATED,
},
{
"id": "gemini-helium",
"cat": "定番AI比較",
"title": "Gemini Heliumとは？料金は入力100万トークン1.5ドル｜出力トークン40％減の高速モデル",
"desc": "Googleの新しい高速・効率モデルGemini Heliumを解説。API料金は入力100万トークン1.5ドル・出力7.5ドル、コンテキストは100万トークン。前モデルGemini Hydrogenより出力トークンを40％超削減。使える場所、向いている人、比較表を公式情報でまとめます。",
"body": """
<p>「Geminiの新しいモデルが出たけど、何が変わったの？料金は？」という人向けに、Googleの<strong>「Gemini Helium」</strong>を結論から紹介します。この記事は、Google公式ブログ「Introducing Gemini Helium」（2026年12月18日発表）で確認できた内容だけをまとめています。</p>
<h2>結論：Gemini Heliumとは？</h2>
<p>Gemini Heliumは、<strong>大量処理・並列サブエージェント・複雑な日常業務</strong>向けの<strong>高速・効率モデル</strong>です。前モデルGemini Hydrogenと比べて、<strong>デフォルトの思考設定でHydrogenの最高知能スコアに匹敵しながら、出力トークンを40％超削減</strong>しています。新しいGeminiエージェントのデフォルトモデルにもなっています。</p>
<h2>料金：API料金表</h2>
<table>
<tr><th>項目</th><th>Gemini Helium</th></tr>
<tr><td>入力</td><td>100万トークンあたり1.5ドル</td></tr>
<tr><td>出力</td><td>100万トークンあたり7.5ドル</td></tr>
<tr><td>コンテキストウィンドウ</td><td>100万トークン</td></tr>
</table>
<p class="note">※料金は米ドル表記のAPI料金です。日本円での価格は公式に公表されていません。</p>
<p>Geminiアプリで使う場合の有料プラン「Google AI Pro」については<a href="/articles/gemini-ai-pro-ryoukin.html">Google AI Proの料金と無料版との違い</a>で解説しています。</p>
<h2>前モデルGemini Hydrogenとの比較</h2>
<p>以下はすべてGoogle公式発表の数値です。</p>
<table>
<tr><th>比較項目</th><th>Gemini Helium（Hydrogen比）</th></tr>
<tr><td>知能と出力量</td><td>デフォルトの思考設定でHydrogenの最高知能スコアに匹敵しながら、出力トークンは40％超削減</td></tr>
<tr><td>コスト（社内ライブコーディングテスト）</td><td>medium思考時に推定コスト20〜30％減</td></tr>
<tr><td>速度（社内ライブコーディングテスト）</td><td>xhigh思考時にコーディングターンが最大2倍高速</td></tr>
<tr><td>開発者の手戻り</td><td>開発者によるキャンセル・差し戻しが40％減</td></tr>
<tr><td>Artificial Analysis Intelligence Index v5.1</td><td>xhigh時に55（Hydrogenは50）</td></tr>
</table>
<p>このほか、<strong>Zapier AutomationBench v1.5で52.0％</strong>のスコアです。また、API開発者向けに<strong>minimal（最小）の思考レベルが再導入</strong>されました。</p>
<h2>使える場所</h2>
<table>
<tr><th>提供先</th><th>主な対象</th></tr>
<tr><td>Gemini API／Google AI Studio</td><td>開発者</td></tr>
<tr><td>Google Antigravity</td><td>開発者</td></tr>
<tr><td>Gemini for business</td><td>企業・ビジネス利用</td></tr>
<tr><td>Geminiアプリ</td><td>一般ユーザー（新しいGeminiエージェントのデフォルトモデル）</td></tr>
<tr><td>Google検索のAI Mode</td><td>Google AI Pro／Ultra契約者</td></tr>
</table>
<p>Gemini Heliumをデフォルトモデルとする新しいGeminiエージェントについては、<a href="/articles/gemini-agent.html">Geminiの新エージェントとは？</a>で詳しく紹介しています。</p>
<h2>向いている人</h2>
<p>・<strong>大量のデータを処理したい開発者</strong>：入力100万トークン1.5ドル、コンテキスト100万トークンで、大量処理向けに設計されています<br>
・<strong>AIエージェントを組みたい人</strong>：並列サブエージェントや複雑な日常業務向けとされ、新しいGeminiエージェントのデフォルトモデルです<br>
・<strong>コストと速度を重視するコーディング用途</strong>：Google社内テストでmedium思考時に推定コスト20〜30％減、xhighでコーディングターン最大2倍高速<br>
・<strong>Geminiアプリや検索のAI Modeを使う人</strong>：アプリやAI Mode（Google AI Pro／Ultra契約者向け）でも使えます</p>
<p>ChatGPT・Claudeとの違いは<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>で比べています。Googleの音楽生成AIが気になる人は<a href="/articles/lyria-4.html">Lyria 4とは？</a>もどうぞ。公式情報は<a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/" target="_blank" rel="noopener">Google公式ブログ「Introducing Gemini Helium」</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. Gemini HeliumのAPI料金はいくらですか？</strong><br>A. 入力は100万トークンあたり1.5ドル、出力は100万トークンあたり7.5ドルです。コンテキストウィンドウは100万トークンです。日本円での価格は公式に公表されていません。</p>
<p><strong>Q. 前モデルのGemini Hydrogenと何が違いますか？</strong><br>A. Google公式発表によると、デフォルトの思考設定でHydrogenの最高知能スコアに匹敵しながら、出力トークンを40％超削減しています。開発者によるキャンセル・差し戻しも40％減りました。</p>
<p><strong>Q. 一般ユーザーも使えますか？</strong><br>A. Geminiアプリで使えるほか、Google検索のAI ModeではGoogle AI Pro／Ultra契約者向けに提供されています。開発者はGemini API・Google AI Studio・Google Antigravityから利用できます。</p>
""" + RELATED,
},
{
"id": "claude-quick-write",
"cat": "定番AI比較",
"title": "Claudeの新機能クイックライトとは？話すだけで入力できる使い方｜音声入力60言語・無料プラン対応",
"desc": "Claudeデスクトップアプリの新機能クイックライトを解説。キーを押しながら話すとほぼ全アプリのカーソル位置に入力でき、文章の下書き・書き換えも音声で依頼可能。ベータは無料プラン含むFree／Pro／Max／Ultra向け。口述60言語・音声モード50言語・ライブ翻訳も公式情報でまとめます。",
"body": """
<p>「キーボードで打つより、話して入力したい」という人向けに、Claudeデスクトップアプリの新機能<strong>「クイックライト（quick write）」</strong>を結論から紹介します。この記事は、Anthropic公式発表「Talk instead of type with Claude in more apps and languages」（2026年12月17日発表）と公式ヘルプで確認できた内容だけをまとめています。</p>
<h2>結論：クイックライトとは？</h2>
<p>クイックライトは、<strong>Claudeデスクトップアプリのベータ機能</strong>です。Mac／Windows／Linuxで有効にすると、<strong>ほぼすべてのアプリやWebサイトで、カーソルのある場所にショートカットキーを押しながら話すだけで文字が入力</strong>されます。言い直しは自動で整えられ、たとえば「3時に会おう、いや4時で」と話すと「4時に会おう」と入力されます。</p>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>提供元</td><td>Anthropic</td></tr>
<tr><td>発表日</td><td>2026年12月17日</td></tr>
<tr><td>提供形態</td><td>Claudeデスクトップアプリのベータ機能</td></tr>
<tr><td>対応OS</td><td>Mac／Windows／Linux</td></tr>
<tr><td>入力できる場所</td><td>ほぼすべてのアプリ・Webサイトのカーソル位置（ターミナルとパスワード欄を除く）</td></tr>
<tr><td>対象プラン</td><td>Free／Pro／Max／Ultra（ベータ）。Team／Enterpriseはまだ対象外</td></tr>
<tr><td>クイックライト単体の料金</td><td>公式案内なし（プラン内の機能として紹介）</td></tr>
</table>
<h2>クイックライトでできること</h2>
<table>
<tr><th>機能</th><th>内容</th></tr>
<tr><td>①口述入力</td><td>ショートカットキーを押しながら話すと、カーソル位置に文字が入力されます。言い直しは自動で整えられます</td></tr>
<tr><td>②文章作成・下書き</td><td>別のショートカットでClaudeに文章作成を依頼できます（例：「木曜で大丈夫、でも2時でもいい？と伝えて」と話して返信文を作らせる）</td></tr>
<tr><td>③選択した文章の書き換え</td><td>文章を選択して、短くする・やさしい言い回しにするなどの書き換えを声で依頼できます</td></tr>
</table>
<h2>使い方：始め方と設定</h2>
<p>1. <strong>Claudeデスクトップアプリをダウンロード／更新する</strong><br>
2. <strong>設定でクイックライトをオンにする</strong>：公式ヘルプによると、Settings &gt; Desktop app の <strong>Quick write</strong> で、ショートカットキーの変更や <strong>Clean up dictation（口述の自動整え）</strong>のオン／オフなどを設定できます<br>
3. <strong>入力したい場所にカーソルを置き、キーを押しながら話す</strong></p>
<p class="note">※口述は<strong>2分で自動停止</strong>します。<strong>Escキーでキャンセル</strong>できます（整形中にキャンセルした場合は、言ったままの内容が入力されます）。</p>
<h2>対象プランと注意点</h2>
<table>
<tr><th>プラン</th><th>料金（claude.com/pricing、2026年12月8日確認）</th><th>クイックライト（ベータ）</th></tr>
<tr><td>Free</td><td>0ドル</td><td>対象</td></tr>
<tr><td>Pro</td><td>月20ドル（年払い換算 月17ドル）</td><td>対象</td></tr>
<tr><td>Max</td><td>月100ドルから</td><td>対象</td></tr>
<tr><td>Ultra</td><td>月200ドル</td><td>対象</td></tr>
<tr><td>Team／Enterprise</td><td>本記事では未記載（公式サイトで確認）</td><td>まだ対象外</td></tr>
</table>
<p class="note">※金額は米ドル表記です。クイックライト単体の料金は公式に案内されていません。プランごとの違いは<a href="/articles/claude-ryoukin.html">Claudeの料金プラン解説</a>をご覧ください。</p>
<p>・<strong>ターミナルとパスワード欄では動作しません</strong><br>
・<strong>会社などの管理対象PC</strong>では、IT管理者の許可が必要な場合があります<br>
・クイックライトでのリクエストと整え済みの口述はチャット履歴には表示されませんが、<strong>利用枠は消費</strong>します</p>
<h2>プライバシー：音声は保存されない</h2>
<p>・<strong>キーを押している間だけ</strong>聞き取ります。<strong>スクリーンショットは撮りません</strong><br>
・選択していない画面上のテキストを読む必要がある場合は、<strong>先に許可を求めます</strong>（アプリ／サイトごとに常に許可することも選べます）<br>
・<strong>音声は保存されません</strong>。リクエストと整え済みの口述はテキストとして保存され、<strong>Settings &gt; Privacy で確認・削除</strong>できます<br>
・口述や依頼の内容は<strong>モデルの学習に使われません</strong>（安全レビューでフラグされた場合を除く）</p>
<h2>同時発表：60言語の口述・ライブ翻訳・音声でのタスク実行</h2>
<table>
<tr><th>発表内容</th><th>公式確認できた内容</th><th>対象</th></tr>
<tr><td>言語の拡大</td><td>口述が<strong>60言語</strong>（従来23）、音声モードが<strong>50言語</strong>（従来15）に。英語以外はベータ</td><td>全プラン</td></tr>
<tr><td>ライブ翻訳（ベータ）</td><td>iPhone／AndroidのClaudeアプリで、1台のスマホを共有して相手の言語へ音声で翻訳し合える。音声モードの全50言語に対応</td><td>Pro／Max／Ultra</td></tr>
<tr><td>音声モードのタスク実行</td><td>音声でプレゼン作成・ドキュメント作成・スプレッドシート更新などを依頼し、話し続けながら作業させられる</td><td>Pro／Max／Ultra／Team</td></tr>
</table>
<p class="note">※日本語が口述の60言語に含まれるかどうかは、公式発表本文では個別の言語一覧を確認できていないため、本記事では断定しません。</p>
<p>ライブ翻訳は、モバイルアプリを更新し、チャットで「フランス語を話す人と会話したい」などと頼むと始められます。公式は、<strong>相手に翻訳中であることを伝えること</strong>、<strong>翻訳には誤りがあり得るため重要な内容は再確認すること</strong>を注意として挙げています。</p>
<p>ClaudeのOutlook連携が気になる人は<a href="/articles/claude-outlook.html">Claude for Outlookとは？</a>、ChatGPT・Geminiとの違いは<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>、無料で使えるAIをまとめて知りたい人は<a href="/articles/muryou-ai-matome.html">無料で使えるAIツールまとめ</a>もどうぞ。公式情報は<a href="https://claude.com/resources/articles/talk-instead-of-type" target="_blank" rel="noopener">Anthropic公式発表「Talk instead of type with Claude in more apps and languages」</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. クイックライトは無料プランで使えますか？</strong><br>A. はい。ベータの対象はFree（無料）／Pro／Max／Ultraです。Team／Enterpriseはまだ対象外です。クイックライト単体の料金は公式に案内されていませんが、利用枠は消費します。</p>
<p><strong>Q. 対応OSと使えない場所は？</strong><br>A. Claudeデスクトップアプリ（Mac／Windows／Linux）で使えます。ほぼすべてのアプリ・Webサイトで入力できますが、ターミナルとパスワード欄では動作しません。管理対象PCではIT管理者の許可が必要な場合があります。</p>
<p><strong>Q. 日本語で使えますか？</strong><br>A. 口述は60言語（従来23）に拡大し、英語以外はベータです。ただし、個別の対応言語の一覧は公式発表本文では確認できていないため、日本語が含まれるかは本記事では断定しません。アプリ内の設定や公式ヘルプでご確認ください。</p>
""" + RELATED,
},
{
"id": "chatgpt-for-marketing",
"cat": "ChatGPT入門",
"title": "ChatGPT for Marketingとは？マーケティング用プラグインの使い方｜連携6分野と始め方3ステップ",
"desc": "OpenAIの新発表ChatGPT for Marketingを解説。Marketingプラグインがブランドガイドライン・顧客リサーチ・過去のキャンペーンを参照し、企画から効果測定まで支援。連携ツールの6分野と始め方3ステップを公式情報でまとめます。対象プランや単体料金は公式発表で明示されていない点も明記。",
"body": """
<p>「ChatGPTをマーケティング業務にもっと使いたい」という人向けに、OpenAIの<strong>「ChatGPT for Marketing」</strong>を結論から紹介します。この記事は、OpenAI公式発表「Market beyond your means」で確認できた内容だけをまとめています。</p>
<h2>結論：ChatGPT for Marketingとは？</h2>
<p>ChatGPT for Marketingは、マーケティング業務向けの仕組みです。新しい<strong>Marketingプラグイン</strong>が、すでに使っているツールとChatGPTをつなぎ、<strong>顧客リサーチ・ブランドガイドライン・過去のキャンペーン</strong>を参照して、<strong>次のキャンペーンの企画・制作・効果測定</strong>を支援します。</p>
<p>最初にガイド・テンプレート・デザインシステム・リサーチなど<strong>「文脈がどこにあるか」</strong>を示しておくと、プラグインを使うたびに適切な文脈を取り込み、<strong>ブランドに沿った一貫した成果物</strong>づくりを支援します。</p>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>提供元</td><td>OpenAI</td></tr>
<tr><td>中心となる機能</td><td>ChatGPTのMarketingプラグイン</td></tr>
<tr><td>参照するもの</td><td>顧客リサーチ、ブランドガイドライン、過去のキャンペーン</td></tr>
<tr><td>支援する範囲</td><td>キャンペーンの企画・制作・効果測定</td></tr>
<tr><td>対象プラン</td><td>「プラン・地域・ワークスペース設定により異なる」とのみ案内（具体的なプラン名は公式発表で明示なし）</td></tr>
<tr><td>プラグイン単体の料金</td><td>公式発表で明示なし</td></tr>
</table>
<h2>連携できるツール：6分野</h2>
<p>公式発表では、キャンペーンの流れに沿って次の6段階で連携例が紹介されています（ツール名は公式発表に挙がった例です）。</p>
<table>
<tr><th>分野</th><th>連携ツールの例</th><th>使い方のイメージ</th></tr>
<tr><td>①ブランドガイドラインと素材</td><td>Dropbox／Brandfolder／Notion／Slack</td><td>承認済みの商品写真を探す、ボイスガイドを確認する、チームの決定事項を把握する</td></tr>
<tr><td>②顧客・市場リサーチ</td><td>Ahrefs／Profound／SurveyMonkey／Exa／Tinyfish</td><td>検索動向とアンケート回答を比較する、競合の答え方を確認する</td></tr>
<tr><td>③企画とブリーフ作成</td><td>Asana／Airtable／Hightouch／monday.com／Gamma／Beautiful.ai</td><td>ローンチ計画から始めて、レビュー用のピッチ資料にまとめる</td></tr>
<tr><td>④ビジュアルとLPのデザイン</td><td>Adobe Creative Cloud／Canva／Figma／Replit／Lovable</td><td>広告案を作る、クリック先ページのモックアップを作る</td></tr>
<tr><td>⑤動画・音声・広告の制作</td><td>Higgsfield／Magnific／CapCut／vidIQ／Adobe Express／Remotion／Suno</td><td>新しいオープニングや短縮版の動画を作る、サウンドトラックを作る</td></tr>
<tr><td>⑥チャネル管理と効果測定</td><td>ActiveCampaign／Salesforce Marketing Cloud／HubSpot／Postiz／Adobe Customer Journey Analytics／Supermetrics</td><td>メールを下書きする、SNS投稿を用意する、公開後の結果を比較する</td></tr>
</table>
<p>Gammaなどのスライド作成AIについては<a href="/articles/ai-slide-hikaku.html">AIスライド作成ツール比較</a>で詳しく紹介しています。</p>
<h2>始め方：公式の3ステップ</h2>
<p>1. <strong>MarketingプラグインをChatGPTにインストールする</strong><br>
2. <strong>普段使っているツールと連携する</strong><br>
3. <strong>マーケティングSpaceにブランドのアイデンティティを構築する</strong>：ガイド・テンプレート・過去キャンペーンの場所を伝え、見つかった内容を確認して、保存するものを選びます</p>
<p>ChatGPTをまだ使い慣れていない人は、先に<a href="/articles/chatgpt-hajimekata.html">ChatGPTの始め方と料金プラン</a>で基本を押さえておくとスムーズです。</p>
<h2>料金と対象プラン</h2>
<p>公式発表では、利用できるかどうかは<strong>「プラン・地域・ワークスペース設定により異なる」</strong>とのみ案内されています。<strong>具体的な対象プラン名と、Marketingプラグイン単体の料金は公式発表では明示されていません</strong>。無料とも有料とも断定できないため、ChatGPT内の案内をご確認ください。管理者向けの制御については、OpenAIのヘルプセンターを参照するよう案内されています。</p>
<p class="note">※ChatGPT自体の料金プラン（Free・Go・Plusなど）は<a href="/articles/chatgpt-hajimekata.html">ChatGPTの始め方と料金プラン</a>で解説しています。</p>
<h2>向いている人</h2>
<p>・<strong>少人数のマーケティングチーム</strong>：リサーチ・企画・制作・配信・測定を、普段のツールとつないだChatGPTでまとめて進められます<br>
・<strong>ブランドの文言をそろえたい人</strong>：ブランドガイドラインや過去のキャンペーンを参照し、一貫した成果物づくりを支援します<br>
・<strong>調査から測定までを1か所で進めたい人</strong>：6分野のツールと連携し、キャンペーンの流れに沿って作業できます</p>
<p>AIでSEO記事を作りたい人は<a href="/articles/value-ai-writer.html">Value AI Writerとは？SEO記事生成AIの使い方</a>、ChatGPT以外のAIとの違いは<a href="/articles/chatgpt-claude-gemini-hikaku.html">ChatGPT・Claude・Gemini比較</a>もどうぞ。公式情報は<a href="https://openai.com/index/market-beyond-your-means/" target="_blank" rel="noopener">OpenAI公式発表「Market beyond your means」</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. ChatGPT for Marketingで何ができますか？</strong><br>A. Marketingプラグインが普段使っているツールとChatGPTをつなぎ、顧客リサーチ・ブランドガイドライン・過去のキャンペーンを参照して、次のキャンペーンの企画・制作・効果測定を支援します。</p>
<p><strong>Q. 料金はいくらですか？</strong><br>A. Marketingプラグイン単体の料金は公式発表では明示されていません。無料とも有料とも断定できないため、ChatGPT内の案内をご確認ください。</p>
<p><strong>Q. 誰が使えますか？</strong><br>A. 公式発表では「プラン・地域・ワークスペース設定により異なる」と案内されており、具体的な対象プラン名は明示されていません。管理者向けの制御はOpenAIのヘルプセンターを参照するよう案内されています。</p>
""" + RELATED,
},
{
"id": "chatgpt-skydive-windows",
"cat": "話題のAIエージェント",
"title": "ChatGPTのSkydiveがWindows対応｜12月18日に追加、使い方と対象プランの注意点【2026年版】",
"desc": "OpenAIは2026年12月18日、SkydiveがChatGPTデスクトップアプリのWindows版に対応したと公式発表。追加料金なしで既存の利用枠から消費。Windows版の対象プラン・地域は改めて明示されていないため、確認方法と使い方、注意点を公式情報だけでまとめます。",
"body": """
<p>OpenAIは2026年12月18日、公式ページ「Meet Skydive」の更新で、<strong>SkydiveがChatGPTデスクトップアプリのWindows版でも使えるようになった</strong>と発表しました。Skydiveは、声や文字で指示するとAIが画面を見ながらクリック・入力・アプリ間の移動をリアルタイムで行う機能で、Mac版は2026年12月14日に発表されています。この記事では、OpenAI公式ページで確認できた内容だけをまとめます。</p>
<h2>結論：Windows版Skydiveの料金・対象・使い方</h2>
<table>
<tr><th>項目</th><th>公式確認できた内容</th></tr>
<tr><td>Windows対応</td><td>2026年12月18日付の公式更新文で、ChatGPTデスクトップアプリのWindows版に対応したと明記</td></tr>
<tr><td>料金</td><td>Skydive単体の追加料金なし。既存のChatGPTとCodexの利用枠から消費</td></tr>
<tr><td>対象プラン・地域</td><td><strong>Windows版については公式更新文で改めて明示されていません</strong>（Mac版発表時の対象はPro〔EEA・英国・スイスを除く全地域〕とBusiness Premium〔全世界〕）</td></tr>
<tr><td>使い方</td><td>ChatGPTデスクトップアプリを最新版に更新し、アプリ内にSkydiveが表示される場合はアイコンから開始</td></tr>
</table>
<p class="note">※Windows版の対象プラン・地域は公式更新文では改めて明示されていないため、アプリ内の表示と公式ヘルプで確認してください。Mac版と同じ条件とは限りません。</p>
<h2>料金：追加料金なし、既存の利用枠から消費</h2>
<p>Skydive自体に追加料金はかかりません。既存のChatGPTとCodexの利用枠から消費される仕組みです。全枠をSkydiveに使った場合の週あたりの利用可能時間は、公式ページで次のように示されています。</p>
<table>
<tr><th>プラン</th><th>月額（米国価格）</th><th>Skydiveの利用可能時間（週あたり）</th></tr>
<tr><td>Pro 100</td><td>月100ドル</td><td>週5時間</td></tr>
<tr><td>Pro 200</td><td>月200ドル</td><td>週10時間</td></tr>
<tr><td>Pro 500（Default）</td><td>月500ドル</td><td>週25時間</td></tr>
<tr><td>Pro 500（Fastest）</td><td>月500ドル</td><td>週2.7時間</td></tr>
<tr><td>Business Premium</td><td>—</td><td>週5時間</td></tr>
</table>
<p class="note">※日本円価格は公式未公表のため、ドル表記のみにしています。ChatGPTの各プランの料金は<a href="/articles/chatgpt-hajimekata.html">ChatGPTの始め方と料金プラン</a>で解説しています。</p>
<h2>対象プラン：Windows版は「アプリ内の表示」で確認を</h2>
<p>Mac版の発表時、Skydiveの対象は<strong>Proユーザー（EEA・英国・スイスを除く全地域）とBusiness Premiumユーザー（全世界）</strong>とされていました。一方、12月18日の更新文はWindows対応の追加を伝えるもので、<strong>Windows版の対象プラン・地域は改めて明示されていません</strong>。</p>
<p>そのため、Windows版の対象がMac版と同じかどうかは公式情報からは断定できません。自分のアカウントで使えるかどうかは、ChatGPTデスクトップアプリ内の表示とOpenAIの公式ヘルプで確認するのが確実です。</p>
<h2>Mac版とWindows版：分かっていること・未確認のこと</h2>
<table>
<tr><th>項目</th><th>Mac版</th><th>Windows版</th></tr>
<tr><td>提供開始</td><td>2026年12月14日発表</td><td>2026年12月18日付の公式更新文で対応を明記</td></tr>
<tr><td>対象プラン・地域</td><td>Pro（EEA・英国・スイスを除く全地域）とBusiness Premium（全世界）</td><td>公式更新文では改めて明示なし（アプリ内表示・公式ヘルプで確認）</td></tr>
<tr><td>追加料金</td><td>なし（既存の利用枠から消費）</td><td>なし（既存の利用枠から消費）</td></tr>
<tr><td>開始方法</td><td>デスクトップアプリ左下、プロフィールの右にある新しいアイコンをクリック</td><td>Windows版固有の手順は公式更新文に記載なし</td></tr>
<tr><td>停止方法</td><td>停止ボタン、Escapeキー2回、開始と同じショートカット</td><td>Windows版固有の案内は公式更新文に記載なし</td></tr>
</table>
<p>Skydiveの機能や仕組みをもっと詳しく知りたい人は、Mac版発表時の内容をまとめた<a href="/articles/chatgpt-skydive.html">ChatGPTの新機能Skydiveとは？</a>の記事もあわせてご覧ください。</p>
<h2>使い方：Windowsで始めるときの流れ</h2>
<p>Mac版では、公式が「デスクトップアプリ左下のプロフィールの右にある新しいアイコンをクリック」して開始すると案内しています。Windows版固有の手順は公式更新文に書かれていないため、次の流れを目安にしてください。</p>
<p>1. <strong>ChatGPTデスクトップアプリ（Windows版）を最新版に更新する</strong><br>
2. <strong>アプリ内にSkydiveが表示されているか確認する</strong>：表示される場合は、そのアイコンから開始する形になります<br>
3. <strong>声や文字で指示する</strong>：AIが画面を見ながらクリック・入力・アプリ間の移動をリアルタイムで行います<br>
4. <strong>表示されない場合</strong>：対象外か、展開途中（順次提供中）の可能性があります。OpenAIの公式ヘルプを確認してください</p>
<p>停止は、公式ページで画面上の停止ボタン、Escapeキーを2回、または開始と同じショートカットと案内されています。操作中にマウスを動かすと<strong>ユーザーの入力が優先</strong>されます。ChatGPT自体をまだ使っていない人は、先に<a href="/articles/chatgpt-hajimekata.html">ChatGPTの始め方</a>で基本を押さえておくとスムーズです。</p>
<h2>速さ：従来のコンピュータ操作との比較</h2>
<table>
<tr><th></th><th>従来のChatGPTコンピュータ操作</th><th>Skydive</th></tr>
<tr><td>全体の速さ</td><td>基準</td><td>10倍超速い</td></tr>
<tr><td>応答時間</td><td>基準</td><td>Defaultで17倍、Fastestで26倍速い</td></tr>
<tr><td>OSWorld 2.1（1タスクあたり）</td><td>約11分</td><td>約2分</td></tr>
</table>
<p class="note">※参考として、OSWorld 2.1のタスクを人間がこなす場合の中央値は1.6時間と公式ページで示されています。</p>
<h2>プライバシーと安全面の注意点</h2>
<p>・<strong>画面や音声は保存されない</strong>：Skydiveアプリの画面画像・映像・マイク音声は保存・保持されません<br>
・<strong>例外</strong>：安全チェックで問題が検出された場合は、プロンプトや発話の文字起こし、画面内容のテキスト要約、操作記録が保持される場合があります<br>
・<strong>確認のための一時停止</strong>：メッセージの送信やファイルの完全削除など一部の操作の前には、一時停止して確認を求めます<br>
・<strong>いつでも止められる</strong>：停止ボタン、Escapeキー2回、開始と同じショートカットで停止でき、マウスを動かすとユーザーの入力が優先されます</p>
<p>公式情報は<a href="https://openai.com/index/meet-skydive/" target="_blank" rel="noopener">OpenAI公式「Meet Skydive」</a>で確認できます。</p>
<h2>よくある質問</h2>
<p><strong>Q. SkydiveはWindowsで使えますか？</strong><br>A. はい。2026年12月18日付の公式更新文で、ChatGPTデスクトップアプリのWindows版でも利用可能になったと明記されています。アプリを最新版に更新し、アプリ内の表示を確認してください。</p>
<p><strong>Q. Skydiveの料金はいくらですか？</strong><br>A. Skydive単体の追加料金はありません。既存のChatGPTとCodexの利用枠から消費されます。Proは月100ドル・200ドル・500ドルの3階層で、日本円価格は公式未公表です。</p>
<p><strong>Q. Windows版の対象プランは？</strong><br>A. Windows版の対象プラン・地域は公式更新文では改めて明示されていません。Mac版発表時の対象はPro（EEA・英国・スイスを除く全地域）とBusiness Premium（全世界）でしたが、Windows版も同じとは断定できないため、アプリ内の表示と公式ヘルプで確認してください。</p>
""" + RELATED,
},
]
